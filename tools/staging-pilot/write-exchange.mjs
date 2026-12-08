import { execFileSync } from "node:child_process";
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { SaxesParser } from "saxes";

const namespace = "http://schemas.microsoft.com/project";

function scheduleTasks(xml) {
  const tasks = [];
  const stack = [];
  const parser = new SaxesParser({ xmlns: true });
  parser.on("doctype", () => { throw new Error("The pilot accepts MSPDI without a DOCTYPE."); });
  parser.on("opentag", tag => stack.push({ name: tag.uri === namespace ? tag.local : "", value: "", children: [] }));
  parser.on("text", text => { if (stack.length) stack.at(-1).value += text; });
  parser.on("closetag", () => {
    const element = stack.pop();
    const parent = stack.at(-1);
    if (element.name === "Task" && parent?.name === "Tasks") tasks.push(element);
    else if (parent) parent.children.push(element);
  });
  parser.write(xml).close();
  return tasks;
}

function field(element, name) {
  const records = element.children.filter(child => child.name === name);
  if (records.length > 1) throw new Error(`Duplicate MSPDI field: ${name}`);
  return records[0]?.value.trim();
}

function exportSchedule(xml, targetUid) {
  const tasks = new Map();
  for (const task of scheduleTasks(xml)) {
    const uid = field(task, "UID");
    if (!uid || tasks.has(uid)) throw new Error("Expected unique MSPDI task UIDs.");
    tasks.set(uid, task);
  }
  if (!tasks.has(targetUid)) throw new Error("The delivery task could not be resolved.");
  return tasks.get(targetUid).children.filter(child => child.name === "PredecessorLink").map(link => {
    const uid = field(link, "PredecessorUID");
    const lag = Number(field(link, "LinkLag"));
    if (!tasks.has(uid) || ![undefined, "0", "false"].includes(field(link, "CrossProject"))
        || field(link, "Type") !== "1" || !["4", "6"].includes(field(link, "LagFormat"))
        || !Number.isSafeInteger(lag) || lag < 0 || lag % 10) {
      throw new Error("The MSPDI predecessor is outside the elapsed-time staging profile.");
    }
    return { uid, elapsedLagMinutes: lag / 10 };
  });
}

const [ifcPath, xmlPath, mappingPath, output] = process.argv.slice(2);
const { elementGuid, taskUid, provenance } = JSON.parse(readFileSync(mappingPath, "utf8"));
const reader = fileURLToPath(new URL("read-ifc.mjs", import.meta.url));
const model = JSON.parse(execFileSync(process.execPath, [reader, ifcPath, "-", elementGuid], { encoding: "utf8" }));
if (model.conversion?.mapUnit !== "METRE") throw new Error("Expected a metric IFC map conversion.");
const { crs, values: [east, north, , axisX, axisY, scale] } = model.conversion;
const [x, y] = model.localPoint;
const length = Math.hypot(axisX, axisY);
const eastNorthMetres = [
  east + scale * (axisX * x - axisY * y) / length,
  north + scale * (axisY * x + axisX * y) / length,
];

const schemaVersion = "0.1.0";
const predecessors = exportSchedule(readFileSync(xmlPath, "utf8"), taskUid);
const uids = [...new Set([taskUid, ...predecessors.map(edge => edge.uid)])].sort();
const localId = uid => `activity-${uid}`;
const exchange = {
  profile: "ORBIT-PROFILE-STAGING",
  version: schemaVersion,
  sources: ["model", "schedule"].map(kind => ({ id: kind, kind, ...provenance[kind] })),
  assets: [{ id: "staging-area", nativeId: elementGuid, source: "model", position: { crs, eastNorthMetres } }],
  activities: uids.map(uid => ({ id: localId(uid), source: "schedule", nativeId: uid })),
  stagingLinks: [{ asset: "staging-area", activity: localId(taskUid) }],
  precedence: predecessors.map(edge => ({
    predecessor: localId(edge.uid), successor: localId(taskUid), type: "finish-to-start",
    elapsedLagMinutes: edge.elapsedLagMinutes,
  })),
};
writeFileSync(output, JSON.stringify(exchange, null, 2) + "\n", { flag: "wx" });
