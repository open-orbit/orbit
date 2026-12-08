import proj4 from "proj4";

// Same-datum NAD83(2011) projection. Both definitions use GRS80.
const transform = proj4(
  "+proj=longlat +ellps=GRS80 +no_defs",
  "+proj=utm +zone=18 +ellps=GRS80 +units=m +no_defs",
);
const [lon, lat, east, north] = process.argv.slice(2).map(Number);
if (![lon, lat, east, north].every(Number.isFinite)) {
  throw new Error("Expected longitude, latitude, easting and northing.");
}
process.stdout.write(JSON.stringify({
  projected: transform.forward([lon, lat]),
  geographic: transform.inverse([east, north]),
}));
