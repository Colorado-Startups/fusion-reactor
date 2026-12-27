#!/usr/bin/env python3
"""Parametric mechanical CAD starter for Fusion Reactor designs (build123d).

Models the three community designs sharing a dry-cooled sCO2 balance-of-plant:
  1. open_lab_micro       (Clock 1 optical-table testbed envelope, 0 MWe)
  2. modular_block_50mw   (50 MWe factory bay, stackable N+1 to 200 MWe)
  3. utility_plant_400mw  (400-500 MWe brownfield pad + dry cooler hall)

All dimensions are meters and represent community v0.1 conceptual goals.

Run stdlib validation (CI default):
  python3 03_hardware/mechanical_cad/reactor_form_factors.py --dry-run

Run STEP/STL export (cloud runner or build123d==0.14.0 env):
  python3 03_hardware/mechanical_cad/reactor_form_factors.py --out build/cad
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class DesignEnvelope:
    name: str
    width_m: float
    depth_m: float
    height_m: float
    wall_m: float
    target_mwe: str
    dry_cooler_bays: int
    alignment_dowels: int = 0


DESIGNS: tuple[DesignEnvelope, ...] = (
    DesignEnvelope(
        name="open_lab_micro",
        width_m=2.40,
        depth_m=1.50,
        height_m=1.20,
        wall_m=0.05,
        target_mwe="0 MWe (Clock 1 bench) / 1-10 MWe (Clock 3 horizon)",
        dry_cooler_bays=0,
        alignment_dowels=0,
    ),
    DesignEnvelope(
        name="modular_block_50mw",
        width_m=18.0,
        depth_m=14.0,
        height_m=12.0,
        wall_m=0.60,
        target_mwe="50 MWe core, stackable 2-4x to 200 MWe",
        dry_cooler_bays=4,
        alignment_dowels=4,
    ),
    DesignEnvelope(
        name="utility_plant_400mw",
        width_m=64.0,
        depth_m=42.0,
        height_m=22.0,
        wall_m=1.20,
        target_mwe="400-500 MWe brownfield / Star Campus",
        dry_cooler_bays=12,
        alignment_dowels=0,
    ),
)


def validate_designs() -> list[str]:
    errs: list[str] = []
    for d in DESIGNS:
        if d.width_m <= 2 * d.wall_m or d.depth_m <= 2 * d.wall_m or d.height_m <= 2 * d.wall_m:
            errs.append(f"{d.name}: dimensions too small for wall thickness {d.wall_m} m")
        if d.name == "modular_block_50mw" and d.alignment_dowels < 4:
            errs.append("modular_block_50mw requires >= 4 alignment dowels for N+1 bay coupling")
        if "MWe" in d.target_mwe and d.name != "open_lab_micro" and d.dry_cooler_bays < 1:
            errs.append(f"{d.name}: power designs must allocate >= 1 dry-cooled sCO2 bay")
    return errs


def build_cad(out_dir: Path) -> list[str]:
    import build123d as bd  # imported lazily so --dry-run stays stdlib-only

    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []

    for d in DESIGNS:
        with bd.BuildPart() as shell:
            bd.Box(d.width_m, d.depth_m, d.height_m)
            # Open-front cutaway bay so the interior core remains visible in STEP/STL viewers.
            with bd.Locations((0.0, -d.wall_m, 0.0)):
                bd.Box(
                    d.width_m - 2.0 * d.wall_m,
                    d.depth_m,
                    d.height_m - 2.0 * d.wall_m,
                    mode=bd.Mode.SUBTRACT,
                )
            if d.alignment_dowels:
                dx = d.width_m / 2.0 - 1.5
                dy = d.depth_m / 2.0 - 1.5
                for sx in (-1.0, 1.0):
                    for sy in (-1.0, 1.0):
                        with bd.Locations((sx * dx, sy * dy, d.height_m / 2.0 + 0.29)):
                            bd.Cylinder(radius=0.35, height=0.60)
        step_path = out_dir / f"{d.name}.step"
        stl_path = out_dir / f"{d.name}.stl"
        # Convert internal meters to standard CAD millimeters for both STEP and STL exports.
        part_mm = shell.part.scale(1000.0)
        bd.export_step(part_mm, str(step_path))
        bd.export_stl(part_mm, str(stl_path))
        exported.extend([str(step_path), str(stl_path)])
    return exported


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or export parametric Fusion Reactor CAD.")
    parser.add_argument("--dry-run", action="store_true", help="Validate dimensions without build123d.")
    parser.add_argument("--out", type=Path, default=Path("build/cad"), help="Output directory for STEP/STL.")
    args = parser.parse_args()

    errs = validate_designs()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        print(json.dumps({"status": "ok", "mode": "dry-run", "designs": [asdict(d) for d in DESIGNS]}, indent=2))
        return 0

    exported = build_cad(args.out)
    print(json.dumps({"status": "ok", "mode": "build", "files": exported}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
