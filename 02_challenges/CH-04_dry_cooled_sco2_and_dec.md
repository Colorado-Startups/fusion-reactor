# CH-04: Dry-Cooled sCO2 Brayton Cycle and Direct Energy Conversion

**Clock:** Clock 2/3 | **Track:** Thermal / Plains Cooling | **Designs:** All three designs (power scales)

## Problem Statement

Northern Colorado's plains are semi-arid and cannot waste drinking water on massive evaporative cooling towers. A fusion power plant built for the plain must reject waste heat using air-cooled dry heat exchangers while maximizing net electrical efficiency.

## Current State

- **Supercritical $\text{CO}_2$ ($\text{sCO}_2$) recompression Brayton research (Clock 1/2):** Sandia National Laboratories and academic studies document roughly `10x` smaller turbomachinery than steam Rankine cycles and strong pairing with dry air-fin cooling at `500` to `700 C` blanket exit temperatures.
- **Ambient temperature challenge:** High summer afternoon air temperatures on arid plains raise compressor inlet temperatures; recompression layouts and dynamic bypass control mitigate efficiency loss without consuming water.
- **Helion Polaris (Clock 2):** Actively testing direct electromagnetic energy recovery from expanding FRC plasma pulses (bypassing thermal turbines for charged-particle energy).
- **NLR (formerly NREL), Golden (Clock 1):** Provides regional grid-integration, thermal storage, and power-electronics research anchoring dry-cooled plant coupling.

## Target Goal

- Open thermodynamic cycle model (`Modular Block 50 MWe` and `Utility Plant 400 to 500 MWe`) targeting `>= 42%` net thermal-to-electric efficiency with **near-zero consumptive water use** using dry air-fin coolers across Front Range seasonal ambient swings (`-20 C` to `40 C`).
- Modular **Direct Energy Conversion (DEC)** interface bay for Clock 3 Pathway C and advanced-fuel upgrades.

## How to Contribute

- Add a dry-cooled $\text{sCO}_2$ enthalpy/efficiency Python model under `03_hardware/simulation/`.
- Compare dry-cooler fin footprints and parasitic fan loads for `50 MWe` vs `400 MWe` plains sites.
