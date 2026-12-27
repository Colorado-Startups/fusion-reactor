# CH-06: Compact HTS Magnets, MgB2 Links, and Cryogenics

**Clock:** Clock 1/2/3 | **Track:** Magnets / Cryo (Pathways B & C) | **Designs:** `Open Lab / Micro`, `Modular Block`, `Utility Plant`

## Problem Statement

While Laser IFE is our flagship Pathway A core, Pathway B (compact HTS tokamaks and stellarators) and Pathway C (pulsed FRC and mirror systems) depend on high-field superconducting magnets (`10` to `20 T`+), quench resilience, and lower-cost cryogenics to fit inside modular envelopes.

## Current State

- **CFS SPARC (Clock 2):** Roughly `80%` built with REBCO HTS toroidal field coils installed and cryogenic systems tested at `8 K`, targeting `2027` first plasma (company-reported).
- **Wendelstein 7-X & Proxima Stellaris (Clock 1/2):** W7-X achieved a `43 s` triple-product record (May 2025); Proxima published the peer-reviewed **Stellaris** HTS quasi-isodynamic stellarator concept.
- **CERN + Fusion for Energy (Clock 1/2):** Formal collaboration on HTS magnets and `20 K` $\text{MgB}_2$ superconducting transfer lines lowering cryogenic overhead.
- **PPPL MUSE (Clock 1):** Replaced complex 3D electromagnets with permanent magnets (`<$60k` 2022 USD parts) inside 3D-printed shells.

## Target Goal

- Open CAD interface standard allowing a Pathway B demountable HTS magnet sector or Pathway C linear FRC coil bank to plug into the same `Modular Block` (`50 MWe`) balance-of-plant bay.
- Reference `20 K` $\text{MgB}_2$ bus and quench-detection wiring specs for `Open Lab` magnet testbeds.

## How to Contribute

- Add demountable coil geometry and `DESC` stellarator equilibrium references under `03_hardware/reactor_core/`.
- Document open-source REBCO tape quench-protection test rigs and cryogenic heat budgets.
