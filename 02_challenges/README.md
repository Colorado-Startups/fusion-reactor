# Grand Challenges (`CH-01` to `CH-10`)

Ten open physics and engineering walls separating today's research lasers and plasma benches from our 5, 10, and 20 year Fusion Reactor vision. Each file defines the problem, current `2026` baseline, target goal, and how anyone can contribute.

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FEF0E9","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  CH01["CH-01<br/>10 Hz Driver & Optics"] --> CH07["CH-07<br/>N+1 Multiplexing"]
  CH02["CH-02<br/>Targets & Fueling"] --> CH03["CH-03<br/>FLiBe & TBR >= 1.15"]
  CH03 --> CH04["CH-04<br/>Dry sCO2 & DEC"]
  CH05["CH-05<br/>Low-Activation Walls"] --> CH03
  CH06["CH-06<br/>HTS / MgB2 Cryo"] --> CH07
  CH05 --> CH08["CH-08<br/>Safety & Part 30"]
  CH04 --> CH09["CH-09<br/>Open Lab to Micro"]
  CH10["CH-10<br/>Open Digital Twin"] --> CH01
```

| ID | Challenge | Horizon Clock | Track |
| --- | --- | --- | --- |
| [`CH-01`](CH-01_high_rep_driver_and_optics.md) | High-repetition (`1` to `10 Hz`) laser drivers, final optics, and beam dumps | Clock 2/3 | Laser IFE (Flagship) |
| [`CH-02`](CH-02_mass_manufactured_targets_and_fueling.md) | Sub-dollar target manufacturing, cryogenic injection, and pellet fueling | Clock 2/3 | Targets / Fueling |
| [`CH-03`](CH-03_liquid_wall_and_tritium_breeding.md) | Flowing FLiBe / ceramic breeding blankets (`TBR >= 1.15`) and closed tritium loop | Clock 2/3 | Neutronics / Blanket |
| [`CH-04`](CH-04_dry_cooled_sco2_and_dec.md) | Near-zero-water dry-cooled $\text{sCO}_2$ Brayton cycle and Direct Energy Conversion | Clock 2/3 | Thermal / Plains Cooling |
| [`CH-05`](CH-05_low_activation_materials_and_waste.md) | `14.1 MeV` neutron-tolerant RAFM/SiC/tungsten materials and LLRW-only waste | Clock 2/3 | Materials / Waste |
| [`CH-06`](CH-06_compact_hts_magnets_and_cryo.md) | Demountable REBCO / `20 K` $\text{MgB}_2$ magnets and quench protection (Pathway B/C) | Clock 1/2/3 | Magnets / Cryo |
| [`CH-07`](CH-07_n_plus_1_reliability_and_remote_maintenance.md) | N+1 multi-chamber multiplexing, cassette swaps, and `>= 92%` availability | Clock 3 | Reliability / Modular Block |
| [`CH-08`](CH-08_inherent_safety_and_part30_licensing.md) | Open safety dossier for NRC proposed `10 CFR Part 30` / `30.32(k)` framework | Clock 2 | Safety / Regulation |
| [`CH-09`](CH-09_open_lab_bench_to_micro_unit.md) | Clock 1 MUSE-class buildable lab bench to Clock 3 `1 to 10 MWe` Micro Unit | Clock 1 / Clock 3 | Community Hardware |
| [`CH-10`](CH-10_open_digital_twin_and_sim_pipeline.md) | Reproducible `$0` pipeline: `Paramak` + `build123d` -> `OpenMC` + `FESTIM` -> `Blender`/`Three.js` | Clock 1/2 | Open Software / CI |
