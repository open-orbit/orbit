import { readFileSync } from "node:fs";
import Ajv2020 from "ajv/dist/2020.js";
import addFormats from "ajv-formats";
import { visit } from "jsonc-parser";

const ajv = new Ajv2020({ allErrors: true });
addFormats(ajv, { formats: ["uri"] });

export function compileProfile(schemaName) {
  const path = new URL(`../../schemas/${schemaName}`, import.meta.url);
  return ajv.compile(JSON.parse(readFileSync(path, "utf8")));
}

const profileSchemas = new Map([
  ["0.1.0-draft.1", compileProfile("staging-exchange.schema.json")],
  ["0.1.0", compileProfile("staging-exchange-0.1.0.schema.json")],
]);

export function schemaForVersion(version) {
  return profileSchemas.get(version) ?? profileSchemas.get("0.1.0");
}

function parseDocument(text) {
  const objectKeys = [];
  let invalid = false;
  visit(text, {
    onObjectBegin() { objectKeys.push(new Set()); },
    onObjectProperty(name) {
      const keys = objectKeys.at(-1);
      if (keys.has(name)) invalid = true;
      keys.add(name);
    },
    onObjectEnd() { objectKeys.pop(); },
    onError() { invalid = true; },
  }, { disallowComments: true, allowTrailingComma: false });
  if (invalid) throw new SyntaxError("Expected strict JSON with unique object keys.");
  return JSON.parse(text);
}

function buildIndex(records, errors, collection) {
  const index = new Map();
  for (const [i, record] of records.entries()) {
    if (index.has(record.id)) errors.push({ code: "id.duplicate", pointer: `/${collection}/${i}/id` });
    index.set(record.id, record);
  }
  return index;
}

function hasCycle(outgoing, incoming) {
  const roots = [...incoming.keys()].filter(id => !incoming.get(id));
  let visited = 0;
  for (let i = 0; i < roots.length; i++) {
    visited++;
    for (const successor of outgoing.get(roots[i])) {
      const count = incoming.get(successor) - 1;
      incoming.set(successor, count);
      if (count === 0) roots.push(successor);
    }
  }
  return visited !== incoming.size;
}

export function validateExchange(text) {
  let document;
  try {
    document = parseDocument(text);
  } catch (error) {
    if (!(error instanceof SyntaxError)) throw error;
    return { errors: [{ code: "json.invalid", pointer: "" }] };
  }
  const schema = schemaForVersion(document?.version);
  if (!schema(document)) {
    return { errors: schema.errors.map(error => ({
      code: `schema.${error.keyword}`, pointer: error.instancePath,
    })) };
  }

  const errors = [];
  const sources = buildIndex(document.sources, errors, "sources");
  const assets = buildIndex(document.assets, errors, "assets");
  const activities = buildIndex(document.activities, errors, "activities");
  for (const [collection, kind] of [["assets", "model"], ["activities", "schedule"]]) {
    const nativeIds = new Set();
    for (const [i, record] of document[collection].entries()) {
      const path = `/${collection}/${i}`;
      const source = sources.get(record.source);
      if (!source) errors.push({ code: "reference.unresolved", pointer: `${path}/source` });
      else if (source.kind !== kind) errors.push({ code: "reference.source-kind", pointer: `${path}/source` });
      const scoped = JSON.stringify([record.source, record.nativeId]);
      if (nativeIds.has(scoped)) errors.push({ code: "id.duplicate", pointer: `${path}/nativeId` });
      nativeIds.add(scoped);
    }
  }

  for (const [i, link] of document.stagingLinks.entries()) {
    if (!assets.has(link.asset)) errors.push({ code: "reference.unresolved", pointer: `/stagingLinks/${i}/asset` });
    if (!activities.has(link.activity)) errors.push({ code: "reference.unresolved", pointer: `/stagingLinks/${i}/activity` });
  }

  const outgoing = new Map([...activities.keys()].map(id => [id, new Set()]));
  const incoming = new Map([...activities.keys()].map(id => [id, 0]));
  const seen = new Set();
  for (const [i, edge] of document.precedence.entries()) {
    const { predecessor: before, successor: after } = edge;
    const path = `/precedence/${i}`;
    const pair = JSON.stringify([before, after]);
    if (seen.has(pair)) errors.push({ code: "id.duplicate", pointer: path });
    seen.add(pair);
    if (!activities.has(before) || !activities.has(after)) {
      errors.push({ code: "reference.unresolved", pointer: path });
    } else if (activities.get(before).source !== activities.get(after).source) {
      errors.push({ code: "reference.schedule-scope", pointer: path });
    } else if (!outgoing.get(before).has(after)) {
      outgoing.get(before).add(after);
      incoming.set(after, incoming.get(after) + 1);
    }
  }
  if (hasCycle(outgoing, incoming)) errors.push({ code: "dependency.cycle", pointer: "/precedence" });

  if (errors.length) return { errors };
  return {
    document,
    errors: [],
    view: {
      links: document.stagingLinks.map(link => {
        const asset = assets.get(link.asset);
        const activity = activities.get(link.activity);
        return {
          modelRevision: sources.get(asset.source).revision,
          scheduleRevision: sources.get(activity.source).revision,
          elementGuid: asset.nativeId,
          position: asset.position,
          activityUid: activity.nativeId,
        };
      }),
      precedence: document.precedence.map(edge => ({
        predecessorUid: activities.get(edge.predecessor).nativeId,
        successorUid: activities.get(edge.successor).nativeId,
        type: edge.type,
        elapsedLagMinutes: edge.elapsedLagMinutes,
      })),
    },
  };
}
