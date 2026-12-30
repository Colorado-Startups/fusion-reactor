# Fusion Reactor Architecture

**A laser-first, multi-pathway modular fusion architecture sharing one open dry-cooled balance-of-plant across three designs: Open Lab / Micro, Modular Block, and Utility Plant.**

Named for the Front Range shortgrass prairie and plasma/fusion energy (Brand Decision 152). No laser fusion machine or commercial fusion plant puts electricity on a grid today. Numbers labeled as goals below are **Clock 3 horizon design targets (`2031` to `2046`)** unless attributed to a dated source in [`research_atlas.md`](research_atlas.md).

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FEF0E9","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart TB
  CORE_A["Pathway A (Flagship): Laser IFE Core<br/>CSU ATLAS / Marvel / Xcimer / Focused Energy / HYLIFE-II"] --> BOP
  CORE_B["Pathway B (Plug-In): Compact HTS Magnetic<br/>MIT MANTA / CFS SPARC / W7-X / Proxima Stellaris / MUSE"] --> BOP
  CORE_C["Pathway C (Plug-In): Pulsed FRC & Z-Pinch<br/>Helion Polaris / TAE / Zap Energy / Realta WHAM"] --> BOP

  subgraph BOP["Shared Open Balance-of-Plant (CC0 1.0)"]
    B1["1 · FLiBe / Ceramic Breeder Blanket & Shield<br/>TBR >= 1.15 goal · ~0.8 to 1.2 m D-T inboard floor"]
    B2["2 · Dry-Cooled sCO2 Brayton Cycle<br/>Air-fin coolers · near-zero water on dry plains"]
    B3["3 · Direct Energy Conversion Bay (Clock 3)<br/>Charged-particle recovery for advanced fuels"]
    B4["4 · Inherent Safety & Part 30 Dossier<br/>Proposed NRC 10 CFR Part 30 · LLRW only"]
  end

  BOP --> D1["Open Lab / Micro<br/>Clock 1 bench (0 MWe)<br/>Clock 3: 1 to 10 MWe"]
  BOP --> D2["Modular Block<br/>50 MWe core (NASEM floor)<br/>Stackable 2 to 4x (200 MWe)"]
  BOP --> D3["Utility Plant<br/>400 to 500 MWe goal<br/>Brownfield / Star Campus"]
```

## Three confinement pathways on one balance-of-plant

| Pathway | Role | Representative Anchors (`2026`) | Shared BOP Interface |
| --- | --- | --- | --- |
| **Pathway A: Laser IFE** | Flagship reference core (honoring Plasma Prairie's laser corridor) | CSU ALEPH/ATLAS, Marvel Fusion, Xcimer Phoenix/Athena, Focused Energy, HYLIFE-II, SOMBRERO, LIFE | Flowing FLiBe liquid wall / solid breeder chamber feeding $\text{sCO}_2$ heat exchangers |
| **Pathway B: Compact HTS Magnetic** | Plug-in open reference module (tokamak & stellarator) | MIT MANTA, CFS SPARC/ARC, W7-X, Proxima Stellaris, Type One Infinity One/Two, UKAEA STEP, CERN HTS/$\text{MgB}_2$, PPPL MUSE | Demountable REBCO / $\text{MgB}_2$ toroidal sector cassettes inside `>= 0.8 m` D-T inboard shield |
| **Pathway C: Pulsed FRC & Z-Pinch** | Plug-in open reference module (linear & direct recovery) | Helion Polaris/Orion, TAE ("Norm"), Zap Energy, Realta WHAM/CoSMo, Avalanche Orbitron, PPPL Direct Fusion Drive | Linear chamber array feeding liquid-metal thermal loop or Clock 3 Direct Energy Conversion |

## Shared open balance-of-plant

| Subsystem | Role | Physics / Engineering Constraint | Clock | Related Challenge |
| --- | --- | --- | --- | --- |
| **Driver / confinement bay** | Heats and compresses fuel to fusion conditions | High-rep KrF or DPSSL (`1` to `10 Hz`) for Laser IFE; `10` to `20 T` HTS or pulsed coils for magnetic/FRC | Clock 1/2/3 | `CH-01`, `CH-06` |
| **Fuel & target injector** | Delivers cryogenic pellets or gas puff accurately | Sub-dollar target cost goal at `86,400` (`1 Hz`) to `864,000` (`10 Hz`) shots/day (arithmetic) | Clock 2/3 | `CH-02` |
| **Breeding blanket & shield** | Absorbs `14.1 MeV` D-T neutrons, breeds tritium, shields hardware | FLiBe ($\text{Li}_2\text{BeF}_4$) breeding saturates around `0.5` to `0.6 m` (`TBR >= 1.15` goal); total D-T inboard blanket + shield envelope `~0.8` to `1.2 m` (not needed on Clock 1 non-fusion benches or Clock 3 aneutronic fuels) | Clock 2/3 | `CH-03`, `CH-05` |
| **Dry-cooled $\text{sCO}_2$ Brayton** | Converts thermal heat to electricity without cooling water | Supercritical $\text{CO}_2$ recompression turbomachinery is roughly `10x` smaller than steam (literature estimate) and pairs with air-fin dry coolers suited for Northern Colorado's dry plains | Clock 2/3 | `CH-04` |
| **Direct Energy Conversion (DEC)** | Captures electricity straight from expanding charged plasma | Targets $D\text{-}^3\text{He}$ / $p\text{-}^{11}\text{B}$ and FRC exhaust, reducing thermal waste | Clock 2 (test) / Clock 3 | `CH-04`, `CH-09` |
| **Safety & NRC Part 30 dossier** | Passive shutdown, tritium accounting, low-level waste | Structured for the NRC proposed `10 CFR Part 30` / `30.32(k)` byproduct-material rulemaking (published `2026-02-26`; ADVANCE Act 2024 Section 205) | Clock 2 | `CH-08` |

## Three modular designs

| Design | Output & Clock | What Contributors Build | Anchor & Physics Basis |
| --- | --- | --- | --- |
| **`Open Lab / Micro`** | **Clock 1 (now):** `0 MWe` testbed; **Clock 3 (`2036+`):** `1` to `10 MWe` goal | 3D-printed permanent-magnet stellarator cage, laser-optics alignment bench, target-injection rig, KiCad pulsed-power & diagnostics boards | PPPL **MUSE** (`<$60k` 2022 USD component cost excluding labor/PSU, zero net power); Clock 3 horizon gated on aneutronic fuels ($D\text{-}^3\text{He}$, $p\text{-}^{11}\text{B}$) + DEC |
| **`Modular Block`** | `50 MWe` core, stackable `2` to `4x` to `200 MWe` goal (Clock 2/3) | Factory-built standardized chamber, dry-cooled $\text{sCO}_2$ skid, and multiplexed driver switchyard for campuses, hospitals, or microgrids | NASEM/DOE `>= 50 MWe` pilot floor; Helion Orion (`50 MWe`), Zap Energy (`50 MWe`), Realta CoSMo; LLNL LIFE multi-chamber multiplexing (`>= 92%` availability goal) |
| **`Utility Plant`** | `400` to `500 MWe` goal (Clock 2/3) | Brownfield drop-in reusing retiring coal switchyards, transmission ties, and plains pads paired with Colorado Compute Star Campuses | PRPA + Xcimer Dec 2026 `400 MW` Rawhide **evaluation MOU** (retiring `280 MW` coal Unit 1 by `2030`); Marvel Fusion (`500 MWe` target); CFS ARC (`400 MWe`); Type One Infinity Two (`350` to `400 MWe`) |

### Why D-T laser IFE does not shrink to `1 to 10 MWe`

Physics sets two hard floors on D-T power plants. First, `14.1 MeV` neutrons require roughly `0.8` to `1.2 m` of inboard breeding blanket and shielding regardless of plant output, so a tiny D-T core becomes dominated by shielding mass and loses neutron economy. Second, multi-megajoule laser drivers carry high fixed capital cost that must be amortized across larger thermal output (or multiplexed across `2` to `4` chambers, per LLNL LIFE studies). That is why **Design 1 (`Open Lab / Micro`)** pairs a buildable Clock 1 `0 MWe` lab bench today with a Clock 3 advanced-fuel Micro Unit horizon rather than promising a pocket D-T laser plant.

## Extreme reliability & inherent safety

1. **No runaway chain reaction.** Turning off the laser, magnets, or fuel feed extinguishes the fusion plasma within milliseconds.
2. **N+1 chamber multiplexing (`Modular Block`).** Optical switches route pulses from one shared driver to `2` to `4` chambers, letting crews swap a cassette while sibling chambers hold baseload output (`>= 92%` availability goal, per LLNL LIFE studies).
3. **Closed tritium accounting.** `OpenMC` neutronics pairs with `FESTIM` hydrogen-transport modeling to keep tritium inventory low and breeding self-sufficient (`TBR >= 1.15` goal).
4. **Low-activation waste.** Choosing reduced-activation ferritic-martensitic (RAFM) steel, SiC/SiC composites, and tungsten armor targets strictly low-level radioactive waste (LLRW) pathways rather than deep geologic spent fuel repositories.
5. **Near-zero water footprint.** Closed-loop dry-cooled $\text{sCO}_2$ heat exchangers eliminate evaporative cooling towers, fitting Northern Colorado's arid plains and honoring `NLR (formerly NREL)` water-efficiency guidance.
