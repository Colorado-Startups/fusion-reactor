#!/usr/bin/env python3
"""Starter OpenMC D-T neutronics model (FLiBe blanket + RAFM/tungsten shield).

Models a 1D spherical shell around a 14.1 MeV D-T neutron source to evaluate
Tritium Breeding Ratio (TBR >= 1.15 conceptual goal) and nuclear heating.

Run stdlib validation (CI default):
  python3 03_hardware/simulation/openmc_neutronics_starter.py --dry-run

Run Monte Carlo transport (requires conda-forge openmc + nuclear data):
  python3 03_hardware/simulation/openmc_neutronics_starter.py --run
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class NeutronicsParams:
    source_energy_mev: float = 14.1
    cavity_radius_cm: float = 320.0
    first_wall_cm: float = 2.0
    flibe_blanket_cm: float = 60.0
    shield_cm: float = 45.0
    li6_enrichment_atom_frac: float = 0.075
    flibe_density_g_cm3: float = 1.94
    particles: int = 10000
    batches: int = 20

    def validate(self) -> list[str]:
        errs: list[str] = []
        if not (13.5 <= self.source_energy_mev <= 14.8):
            errs.append(f"source_energy_mev outside D-T range (13.5..14.8): {self.source_energy_mev}")
        if self.cavity_radius_cm <= 0.0 or self.first_wall_cm <= 0.0 or self.shield_cm <= 0.0:
            errs.append("cavity_radius_cm, first_wall_cm, and shield_cm must be > 0")
        if self.flibe_density_g_cm3 <= 0.0:
            errs.append("flibe_density_g_cm3 must be > 0")
        if self.flibe_blanket_cm < 50.0:
            errs.append(f"flibe_blanket_cm {self.flibe_blanket_cm} < 50 cm minimum breeding zone")
        inboard_cm = self.first_wall_cm + self.flibe_blanket_cm + self.shield_cm
        if inboard_cm < 80.0:
            errs.append(f"total D-T inboard thickness {inboard_cm} cm < 80 cm conceptual floor")
        if not (0.01 <= self.li6_enrichment_atom_frac <= 0.95):
            errs.append("li6_enrichment_atom_frac must be in [0.01, 0.95]")
        if self.particles < 100 or self.batches < 2:
            errs.append("particles >= 100 and batches >= 2 required")
        return errs


def run_openmc(params: NeutronicsParams) -> dict[str, float]:
    import openmc  # lazy import so --dry-run stays stdlib-only

    flibe = openmc.Material(name="FLiBe")
    flibe.set_density("g/cm3", params.flibe_density_g_cm3)
    flibe.add_nuclide("Li6", 2.0 * params.li6_enrichment_atom_frac)
    flibe.add_nuclide("Li7", 2.0 * (1.0 - params.li6_enrichment_atom_frac))
    flibe.add_element("Be", 1.0)
    flibe.add_element("F", 4.0)

    tungsten = openmc.Material(name="TungstenFirstWall")
    tungsten.set_density("g/cm3", 19.25)
    tungsten.add_element("W", 1.0)

    shield_mat = openmc.Material(name="RAFMShield")
    shield_mat.set_density("g/cm3", 7.8)
    shield_mat.add_element("Fe", 0.89, percent_type="wo")
    shield_mat.add_element("Cr", 0.09, percent_type="wo")
    shield_mat.add_element("W", 0.011, percent_type="wo")
    shield_mat.add_element("C", 0.009, percent_type="wo")

    r1 = openmc.Sphere(r=params.cavity_radius_cm)
    r2 = openmc.Sphere(r=params.cavity_radius_cm + params.first_wall_cm)
    r3 = openmc.Sphere(r=params.cavity_radius_cm + params.first_wall_cm + params.flibe_blanket_cm)
    r4 = openmc.Sphere(
        r=params.cavity_radius_cm + params.first_wall_cm + params.flibe_blanket_cm + params.shield_cm,
        boundary_type="vacuum",
    )

    c_void = openmc.Cell(name="cavity", region=-r1)
    c_fw = openmc.Cell(name="first_wall", fill=tungsten, region=+r1 & -r2)
    c_blanket = openmc.Cell(name="flibe_blanket", fill=flibe, region=+r2 & -r3)
    c_shield = openmc.Cell(name="shield", fill=shield_mat, region=+r3 & -r4)

    model = openmc.Model(
        materials=openmc.Materials([flibe, tungsten, shield_mat]),
        geometry=openmc.Geometry([c_void, c_fw, c_blanket, c_shield]),
    )
    model.settings.run_mode = "fixed source"
    model.settings.particles = params.particles
    model.settings.batches = params.batches
    src = openmc.IndependentSource()
    src.space = openmc.stats.Point((0.0, 0.0, 0.0))
    src.energy = openmc.stats.Discrete([params.source_energy_mev * 1e6], [1.0])
    model.settings.source = src

    tbr_tally = openmc.Tally(name="TBR")
    tbr_tally.filters = [openmc.CellFilter(c_blanket)]
    tbr_tally.scores = ["(n,Xt)", "heating"]
    model.tallies = openmc.Tallies([tbr_tally])

    sp_path = model.run()
    with openmc.StatePoint(sp_path) as sp:
        vals = sp.get_tally(name="TBR").mean.ravel()
        mean_tbr = float(vals[0])
        mean_heating_ev = float(vals[1]) if len(vals) > 1 else 0.0
    return {
        "tbr_mean": mean_tbr,
        "heating_ev_per_src": mean_heating_ev,
        "particles": float(params.particles),
        "batches": float(params.batches),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or run starter OpenMC FLiBe neutronics model.")
    parser.add_argument("--dry-run", action="store_true", help="Validate parameters without openmc.")
    parser.add_argument("--run", action="store_true", help="Execute OpenMC transport (requires conda-forge env).")
    args = parser.parse_args()

    params = NeutronicsParams()
    errs = params.validate()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.run:
        result = run_openmc(params)
        print(json.dumps({"status": "ok", "mode": "openmc-run", "result": result}, indent=2))
        return 0

    print(
        json.dumps(
            {
                "status": "ok",
                "mode": "dry-run",
                "target_tbr_goal": 1.15,
                "params": asdict(params),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
