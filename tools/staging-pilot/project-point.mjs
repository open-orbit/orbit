import proj4 from "proj4";

const [crs, eastingText, northingText] = process.argv.slice(2);
const eastNorth = [Number(eastingText), Number(northingText)];
if (crs !== "EPSG:32618" || !eastNorth.every(Number.isFinite)) {
  throw new Error("Expected an EPSG:32618 point with finite easting and northing.");
}

const transform = proj4(crs, "EPSG:4326");
const lonLat = transform.forward(eastNorth);
process.stdout.write(JSON.stringify({
  lonLat,
  restoredEastNorth: transform.inverse(lonLat),
  centralMeridianEastNorth: transform.inverse([-75, 0]),
}));
