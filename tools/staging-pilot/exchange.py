"""Build the Staging Exchange draft document for the verified pilot crosswalk."""


class MappingLoss(ValueError):
    """Indicate that the source semantics cannot be represented by this draft."""


def elapsed_lag(predecessor):
    if predecessor["type"] != "1":
        raise MappingLoss("Only an MSPDI finish-to-start predecessor can be exported.")
    lag = predecessor["lagTenthsOfAMinute"]
    if predecessor["lagFormat"] not in {"4", "6"}:
        raise MappingLoss("The source must explicitly use elapsed minutes or elapsed hours.")
    if lag < 0 or lag % 10:
        raise MappingLoss("The draft requires nonnegative whole elapsed minutes.")
    return lag // 10


def build_exchange(model, schedule, east_north, provenance):
    delivery = schedule["taskUid"]
    native_ids = sorted({delivery, *(row["uid"] for row in schedule["predecessors"])})
    activity_ids = {uid: f"activity-{uid}" for uid in native_ids}
    return {
        "profile": "ORBIT-PROFILE-STAGING",
        "version": "0.1.0-draft.1",
        "sources": [
            {"id": source, "kind": source, **provenance[source]}
            for source in ("model", "schedule")
        ],
        "assets": [{
            "id": "staging-area", "source": "model", "nativeId": model["elementGuid"],
            "position": {"crs": model["conversion"]["crs"], "eastNorthMetres": east_north},
        }],
        "activities": [
            {"id": activity_ids[uid], "source": "schedule", "nativeId": uid} for uid in native_ids
        ],
        "stagingLinks": [{"asset": "staging-area", "activity": activity_ids[delivery]}],
        "precedence": [
            {"predecessor": activity_ids[row["uid"]], "successor": activity_ids[delivery],
             "type": "finish-to-start", "elapsedLagMinutes": elapsed_lag(row)}
            for row in schedule["predecessors"]
        ],
    }
