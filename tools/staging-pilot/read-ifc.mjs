import { readFileSync, writeFileSync } from "node:fs";
import {
  IfcAPI, IFCPROJECT, IFCBUILDINGELEMENTPROXY, IFCMAPCONVERSION,
  IFCRELASSIGNSTOPROCESS,
} from "web-ifc";

const [source, output, elementGuid] = process.argv.slice(2);
const api = new IfcAPI();
await api.Init();
const model = api.OpenModel(new Uint8Array(readFileSync(source)));
try {
  function lines(type) {
    const ids = api.GetLineIDsWithType(model, type);
    return Array.from({length: ids.size()}, (_, index) => api.GetLine(model, ids.get(index), true));
  }

  const [project] = lines(IFCPROJECT);
  const [conversion] = lines(IFCMAPCONVERSION);
  const element = lines(IFCBUILDINGELEMENTPROXY).find(item => item.GlobalId.value === elementGuid);
  const assignments = lines(IFCRELASSIGNSTOPROCESS)
    .filter(link => link.RelatedObjects.some(item => item.GlobalId.value === elementGuid))
    .map(link => link.RelatingProcess.Identification.value);

  const result = {
    schema: api.GetModelSchema(model),
    projectGuid: project.GlobalId.value,
    elementGuid: element.GlobalId.value,
    localUnit: String(project.UnitsInContext.Units[0].Name.value).replaceAll(".", ""),
    localPoint: element.ObjectPlacement.RelativePlacement.Location.Coordinates.map(coordinate => coordinate.value),
    assignments,
    conversion: conversion ? {
      crs: conversion.TargetCRS.Name.value,
      mapUnit: String(conversion.TargetCRS.MapUnit.Name.value).replaceAll(".", ""),
      values: ["Eastings", "Northings", "OrthogonalHeight", "XAxisAbscissa", "XAxisOrdinate", "Scale"]
        .map(field => conversion[field].value),
    } : null,
  };
  if (output !== "-") {
    writeFileSync(output, api.SaveModel(model));
  }
  process.stdout.write(JSON.stringify(result));
} finally {
  api.CloseModel(model);
}
