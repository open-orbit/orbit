"""Compare the fixture's horizontal UTM coordinates in PROJ and Proj4js."""

import json
import math
import subprocess
from importlib.metadata import version
from pathlib import Path

from pyproj import Geod, Transformer, proj_version_str

HERE = Path(__file__).resolve().parent


def check_horizontal_crs(crs, projected_point, tolerance_metres):
    east, north, _height = projected_point
    geographic = Transformer.from_crs(crs, "EPSG:4326", always_xy=True)
    projected = Transformer.from_crs("EPSG:4326", crs, always_xy=True)
    lon_lat = geographic.transform(east, north, errcheck=True)

    result = subprocess.run(
        ["node", str(HERE / "project-point.mjs"), crs, str(east), str(north)],
        check=True, capture_output=True, text=True,
    )
    javascript = json.loads(result.stdout)
    javascript_lon_lat = javascript["lonLat"]
    distance = Geod(ellps="WGS84").inv(*lon_lat, *javascript_lon_lat)[2]
    discrepancies = {
        "engineAgreement": distance,
        "projRoundTrip": math.dist((east, north), projected.transform(*lon_lat, errcheck=True)),
        "proj4jsRoundTrip": math.dist((east, north), javascript["restoredEastNorth"]),
        "projControlPoint": math.dist((500000, 0), projected.transform(-75, 0, errcheck=True)),
        "proj4jsControlPoint": math.dist((500000, 0), javascript["centralMeridianEastNorth"]),
    }
    for check, error in discrepancies.items():
        if not math.isfinite(error) or error > tolerance_metres:
            raise ValueError(f"{check}: discrepancy {error} m exceeds {tolerance_metres} m")

    return {
        "sourceCrs": crs,
        "targetCrs": "EPSG:4326",
        "sourceAxisOrder": ["easting", "northing"],
        "targetAxisOrder": ["longitude", "latitude"],
        "eastNorthMetres": [east, north],
        "horizontalToleranceMetres": tolerance_metres,
        "engines": {
            "proj": {"version": proj_version_str, "pyproj": version("pyproj"), "lonLat": lon_lat},
            "proj4js": {
                "version": json.loads((HERE / "node_modules/proj4/package.json").read_text())["version"],
                "lonLat": javascript_lon_lat,
            },
        },
        "discrepanciesMetres": discrepancies,
    }
