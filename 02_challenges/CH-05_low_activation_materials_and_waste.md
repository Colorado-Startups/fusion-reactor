# CH-05: Low-Activation Materials and Minimal-Waste Lifecycle

**Clock:** Clock 2/3 | **Track:** Materials / Waste | **Designs:** `Modular Block`, `Utility Plant`

## Problem Statement

`14.1 MeV` D-T fusion neutrons cause displacement damage (dpa), helium embrittlement, and radioactivation inside structural walls. Keeping waste strictly low-level and avoiding multi-century geologic repositories requires disciplined material selection from day one.

## Current State

- **Tungsten-wall long-pulse runs (Clock 1):** France's **WEST** tokamak exceeded `20 min` tungsten-wall plasma discharges in early 2025; JT-60SA upgraded in-vessel wall protection ahead of `2026` restart commissioning.
- **Liquid-wall protection (Clock 1/2):** HYLIFE-II and Xcimer Athena interpose flowing molten salt between the micro-explosion and structural steel, cutting first-wall dpa sharply.
- **Reduced-activation alloys:** RAFM steels (e.g., Eurofer97 / F82H) and SiC/SiC ceramic composites are baseline candidates engineered to decay to Class A/C low-level waste over human timescales rather than millennia.

## Target Goal

- Maintain an open `OpenMC`-compatible material card library tagging every alloy, coolant, and shielding compound by neutron activation and NRC `10 CFR Part 20` / `Part 61` low-level waste disposal class.
- Design replaceable first-wall cassettes with targeted multi-year service intervals.

## How to Contribute

- Extend material compositions in `03_hardware/simulation/openmc_neutronics_starter.py`.
- Document recycling and hands-on clearance pathways for activated RAFM steel and FLiBe salts.
