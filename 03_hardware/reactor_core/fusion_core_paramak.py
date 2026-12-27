#!/usr/bin/env python3
"""Parametric fusion core envelope generator (Paramak / build123d).

Models three confinement pathways sharing one dry-cooled balance-of-plant:
  - Pathway A (Flagship): Laser IFE liquid-wall FLiBe spherical chamber
  - Pathway B (Plug-In): Compact HTS toroidal tokamak/stellarator build
  - Pathway C (Plug-In): Pulsed linear FRC / Z-pinch chamber

All dimensions are meters and represent community v0.1 conceptual goals.

Run stdlib validation (CI default):
  python3 03_hardware/reactor_core/fusion_core_paramak.py --dry-run

Run STEP/STL export (requires conda-forge environment.yml):
  python3 03_hardware/reactor_core/fusion_core_paramak.py --out build/core
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

MIN_FLIBE_BREEDING_M = 0.50
MIN_DT_INBOARD_ENVELOPE_M = 0.80


@dataclass(frozen=True)
class CoreSpec:
    pathway: str
    geometry: str
    cavity_radius_m: float
    flibe_blanket_m: float
    shield_m: float
    wall_m: float
    length_m: float = 0.0
    major_radius_m: float = 0.0


CORE_SPECS: tuple[CoreSpec, ...] = (
    CoreSpec(
        pathway="laser_ife_flagship",
        geometry="spherical_liquid_wall",
        cavity_radius_m=3.20,
        flibe_blanket_m=0.60,
        shield_m=0.45,
        wall_m=0.08,
    ),
    CoreSpec(
        pathway="compact_hts_magnetic",
        geometry="toroidal_sector",
        cavity_radius_m=1.10,
        flibe_blanket_m=0.55,
        shield_m=0.35,
        wall_m=0.06,
        major_radius_m=3.40,
    ),
    CoreSpec(
        pathway="pulsed_frc_linear",
        geometry="cylindrical_linear",
        cavity_radius_m=1.20,
        flibe_blanket_m=0.55,
        shield_m=0.35,
        wall_m=0.06,
        length_m=8.00,
    ),
)


def validate_cores() -> list[str]:
    errs: list[str] = []
    for spec in CORE_SPECS:
        if spec.cavity_radius_m <= 0.0 or spec.wall_m <= 0.0:
            errs.append(f"{spec.pathway}: cavity_radius_m and wall_m must be > 0")
            continue
        if spec.flibe_blanket_m < MIN_FLIBE_BREEDING_M:
            errs.append(
                f"{spec.pathway}: FLiBe blanket {spec.flibe_blanket_m} m < {MIN_FLIBE_BREEDING_M} m breeding floor"
            )
        inboard_total = spec.flibe_blanket_m + spec.shield_m + spec.wall_m
        if inboard_total < MIN_DT_INBOARD_ENVELOPE_M:
            errs.append(
                f"{spec.pathway}: D-T inboard blanket+shield+wall {inboard_total:.2f} m < "
                f"{MIN_DT_INBOARD_ENVELOPE_M} m conceptual floor"
            )
        if spec.geometry == "toroidal_sector":
            required_major = spec.cavity_radius_m + inboard_total + 0.50
            if spec.major_radius_m < required_major:
                errs.append(
                    f"{spec.pathway}: major_radius_m {spec.major_radius_m:.2f} m leaves < 0.50 m bore "
                    f"(need >= {required_major:.2f} m)"
                )
        if spec.geometry == "cylindrical_linear" and spec.length_m <= 2.0 * spec.cavity_radius_m:
            errs.append(f"{spec.pathway}: linear chamber length_m must exceed 2 * cavity_radius_m")
    return errs


def export_cores(out_dir: Path) -> list[str]:
    import build123d as bd  # lazy import so --dry-run stays stdlib-only

    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []

    for spec in CORE_SPECS:
        outer_r = spec.cavity_radius_m + spec.wall_m + spec.flibe_blanket_m + spec.shield_m
        with bd.BuildPart() as core:
            if spec.geometry == "spherical_liquid_wall":
                bd.Sphere(radius=outer_r)
                bd.Sphere(radius=spec.cavity_radius_m, mode=bd.Mode.SUBTRACT)
            elif spec.geometry == "toroidal_sector":
                bd.Torus(major_radius=spec.major_radius_m, minor_radius=outer_r)
                bd.Torus(major_radius=spec.major_radius_m, minor_radius=spec.cavity_radius_m, mode=bd.Mode.SUBTRACT)
            else:
                bd.Cylinder(radius=outer_r, height=spec.length_m)
                bd.Cylinder(radius=spec.cavity_radius_m, height=spec.length_m + 0.02, mode=bd.Mode.SUBTRACT)
        step_path = out_dir / f"{spec.pathway}.step"
        stl_path = out_dir / f"{spec.pathway}.stl"
        # Convert internal meters to standard CAD millimeters for both STEP and STL exports.
        part_mm = core.part.scale(1000.0)
        bd.export_step(part_mm, str(step_path))
        bd.export_stl(part_mm, str(stl_path))
        exported.extend([str(step_path), str(stl_path)])
    return exported


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or export parametric fusion core envelopes.")
    parser.add_argument("--dry-run", action="store_true", help="Validate dimensions without CAD libraries.")
    parser.add_argument("--out", type=Path, default=Path("build/core"), help="Output directory for STEP/STL.")
    args = parser.parse_args()

    errs = validate_cores()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        payload = {
            "status": "ok",
            "mode": "dry-run",
            "min_flibe_breeding_m": MIN_FLIBE_BREEDING_M,
            "min_dt_inboard_envelope_m": MIN_DT_INBOARD_ENVELOPE_M,
            "cores": [asdict(c) for c in CORE_SPECS],
        }
        print(json.dumps(payload, indent=2))
        return 0

    files = export_cores(args.out)
    print(json.dumps({"status": "ok", "mode": "build", "files": files}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
