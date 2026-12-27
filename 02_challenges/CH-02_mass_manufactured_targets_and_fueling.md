# CH-02: Mass-Manufactured Targets, Injection, and Fueling

**Clock:** Clock 2/3 | **Track:** Targets / Fueling | **Designs:** `Modular Block`, `Utility Plant`

## Problem Statement

A laser fusion plant firing `1 Hz` consumes `86,400` targets per day (`31.5 million` per year, arithmetic); at `10 Hz` it consumes `864,000` per day (`315 million` per year, arithmetic). Research-grade diamond capsules costing thousands of dollars each make commercial electricity impossible.

## Current State

- **NIF gradient-doped diamond capsules (Clock 1):** Enabled the `8.6 MJ` April 2025 ignition record via continuous tungsten gradient doping (per LLNL), fabricated as custom low-volume research targets.
- **Xcimer Athena (Clock 2 design):** Targets larger, lower-rep (`<= 1 Hz`) capsules to relax target-rate and tolerance pressure (per Xcimer Energy, `2026`).
- **Continuous pellet fueling on W7-X (Clock 1):** Enabled the `43 s` May 2025 stellarator triple-product record alongside ORNL/PPPL injectors (reference baseline for Pathway B magnetic fueling).

## Target Goal

Open conceptual designs for:
- Sub-dollar (`<$0.25` to `$0.50` goal) mass-producible direct-drive or fast-ignition target capsules using automated microfluidics/additive tooling.
- Cryogenic injection, chamber-flight tracking, and beam-steering tolerances to hit moving targets reliably at `1` to `10 Hz`.

## How to Contribute

- Model cryogenic injection trajectories and tracking jitter budgets in Python under `03_hardware/`.
- Document open-source target-fabrication and pellet-fueling literature in `01_vision/research_atlas.md`.
