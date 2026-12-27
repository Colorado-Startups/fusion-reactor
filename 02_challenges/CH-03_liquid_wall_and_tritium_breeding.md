# CH-03: Liquid-Wall Blankets, Tritium Breeding, and Closed Fuel Cycle

**Clock:** Clock 2/3 | **Track:** Neutronics / Blanket | **Designs:** `Modular Block`, `Utility Plant`

## Problem Statement

D-T fusion consumes tritium, which is scarce in nature and must be bred inside the reactor by capturing `14.1 MeV` neutrons in lithium blankets while keeping structural steel walls alive for decades.

## Current State

- **Historical open studies (Clock 1):** LLNL **HYLIFE-II** uses cascading jets of molten FLiBe ($\text{Li}_2\text{BeF}_4$) to shield structural walls and breed tritium without pure-lithium fire hazards; UW-Madison **SOMBRERO** uses a moving solid lithium-ceramic pebble bed.
- **MIT MANTA (Clock 1 study):** Models a FLiBe molten-salt immersion blanket achieving `TBR = 1.15` (per MIT/Columbia `2024`).
- **Xcimer Athena (Clock 2 preconceptual):** Uses a flowing molten-salt liquid wall chamber approved in DOE's June 2026 preconceptual review.
- **Open simulation stack (Clock 1):** `Paramak` + `DAGMC` + `OpenMC` + `FESTIM` run tritium breeding and permeation analyses openly today (`conda-forge`).

## Target Goal

- Validate an open `OpenMC` FLiBe ($\text{Li}_2\text{BeF}_4$) breeding model achieving **`TBR >= 1.15`** within a `0.5` to `0.6 m` breeding zone (`~0.8` to `1.2 m` total D-T inboard blanket + magnet-shield envelope).
- Pair `OpenMC` heating outputs with `FESTIM` permeation curves to minimize site tritium inventory.

## How to Contribute

- Run and refine `03_hardware/simulation/openmc_neutronics_starter.py` (arriving in PR #3) using `03_hardware/environment.yml`.
- Contribute ceramic breeder vs FLiBe corrosion, beryllium toxicity, and safety trade-off tables.
