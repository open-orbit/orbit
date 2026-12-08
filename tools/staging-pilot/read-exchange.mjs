import { readFileSync } from "node:fs";

// Consume the profile's resolved fields independently of the Python producer.
const exchange = JSON.parse(readFileSync(process.argv[2], "utf8"));
const sources = new Map(exchange.sources.map(source => [source.id, source]));
const assets = new Map(exchange.assets.map(asset => [asset.id, asset]));
const activities = new Map(exchange.activities.map(activity => [activity.id, activity]));

const links = exchange.stagingLinks.map(link => {
  const asset = assets.get(link.asset);
  const activity = activities.get(link.activity);
  return {
    modelRevision: sources.get(asset.source).revision,
    scheduleRevision: sources.get(activity.source).revision,
    elementGuid: asset.nativeId,
    position: asset.position,
    activityUid: activity.nativeId,
  };
});
const precedence = exchange.precedence.map(relation => ({
  predecessorUid: activities.get(relation.predecessor).nativeId,
  successorUid: activities.get(relation.successor).nativeId,
  type: relation.type,
  elapsedLagMinutes: relation.elapsedLagMinutes,
}));
process.stdout.write(JSON.stringify({ links, precedence }));
