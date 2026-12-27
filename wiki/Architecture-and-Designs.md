# Architecture and Three Designs

Our repository uses a **laser-first, multi-pathway modular architecture**: one shared dry-cooled balance-of-plant supporting three plug-in confinement cores across three designs.

| Design | Output & Clock | What Contributors Build |
| --- | --- | --- |
| **Open Lab / Micro** | Clock 1: `0 MWe` testbed; Clock 3: `1` to `10 MWe` | PPPL MUSE-class `<$60k` (2022 USD parts) permanent-magnet cage, laser-alignment rig, KiCad diagnostics |
| **Modular Block** | `50 MWe` core, stackable `2` to `4x` (`200 MWe`, Clock 2/3) | Standardized chamber + dry-cooled $\text{sCO}_2$ bay + N+1 shared-driver switchyard |
| **Utility Plant** | `400` to `500 MWe` goal (Clock 2/3) | Coal-brownfield drop-in (`Rawhide` MOU class) paired with Star Compute Campuses |

Read the full specification in [`01_vision/architecture.md`](https://github.com/Colorado-Startups/fusion-reactor/blob/main/01_vision/architecture.md) and [`01_vision/three_clock_roadmap.md`](https://github.com/Colorado-Startups/fusion-reactor/blob/main/01_vision/three_clock_roadmap.md).
