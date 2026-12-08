"""Render the ORBIT overview diagrams with Open Diagram."""

import json
from pathlib import Path

from open_diagram import Diagram, Panel, Tiles

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "docs/figures"


def architecture():
    modules = json.loads((ROOT / "registry/modules.json").read_text())["entries"]
    diagram = Diagram("How ORBIT connects the built environment", tag="SPECIFICATION ARCHITECTURE")
    tiers = diagram.stack([
        Panel("Source systems", Tiles(["BIM and IFC", "GIS and CRS", "Schedules", "Site observations"], cols=4)),
        Panel("Canonical ORBIT specification", Tiles(["Core", "Profiles", "Schemas", "Conformance"], cols=4), tone="accent"),
        Panel("Domain modules", Tiles([m["name"] for m in modules if m["id"] != "ORBIT-MOD-CORE"], cols=5)),
        Panel("Applications", Tiles(["Execution planning", "Infrastructure", "Building operations"], cols=3)),
    ], gap=38)
    for earlier, later in zip(tiers, tiers[1:]):
        diagram.link(earlier, later, start="bottom", end="top")
    return diagram


def ecosystem():
    repos = json.loads((ROOT / "ecosystem.json").read_text())["repositories"]
    planned = [r["name"] for r in repos if r["status"] == "planned"]
    diagram = Diagram("One specification, independent implementations", tag="REPOSITORY ECOSYSTEM")
    profile, core, implementations = diagram.stack([
        Panel("Organization profile", [".github  ·  Entry point and conventions"]),
        Panel("Canonical specification", ["orbit  ·  Modules, profiles, schemas, conformance"], tone="accent"),
        Panel("Future repositories", Tiles(planned, cols=3), status="planned"),
    ], gap=42)
    diagram.link(profile, core, start="bottom", end="top")
    diagram.link(core, implementations, start="bottom", end="top", kind="planned")
    registry = diagram.right_of(core, Panel("Research evidence", ["orbit-registry  ·  Standards and assessments"]), gap=60, align="center")
    diagram.link(registry, core, start="left", end="right")
    return diagram


if __name__ == "__main__":
    architecture().save(str(FIGURES / "orbit-system-overview"), png=False)
    ecosystem().save(str(FIGURES / "orbit-repository-overview"), png=False)
