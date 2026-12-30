<img src="https://raw.githubusercontent.com/Colorado-Startups/brand/v6.1.0/dist/crests/plasma-prairie-512.png" alt="Plasma Prairie crest" width="76">

# Fusion Reactor

**An open-source community project from Plasma Prairie designing a clean, near-zero-water, inherently safe, modular fusion reactor across three designs: Open Lab / Micro, Modular Block, and Utility Plant.**

Named for the Front Range shortgrass prairie and plasma/fusion energy (Brand Decision 152). No laser fusion machine or commercial fusion plant puts electricity on a grid today. This repository invites plasma physicists, laser engineers, neutronics modelers, mechanical CAD designers, 3D artists, and curious peers worldwide to design and iteratively build open-source fusion hardware together under `CC0 1.0`.

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FEF0E9","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart TB
  CORE["Laser-First Multi-Pathway Architecture (Shared CC0 1.0 Spec)<br/>Flagship: Laser IFE | Plug-Ins: Compact HTS Magnetic & Pulsed FRC<br/>FLiBe Blanket (TBR >= 1.15 goal) | Dry-Cooled sCO2 Brayton | NRC Part 30 Dossier"]
  CORE --> D1["Open Lab / Micro<br/>Clock 1 buildable bench (0 MWe)<br/>Clock 3: 1 to 10 MWe horizon"]
  CORE --> D2["Modular Block<br/>50 MWe factory core (NASEM floor)<br/>Stackable 2 to 4x to 200 MWe (N+1)"]
  CORE --> D3["Utility Plant<br/>400 to 500 MWe brownfield drop-in<br/>Rawhide / Star Campus class"]
```

## Three clocks (honesty first)

We keep what operates today strictly separate from what is piloting now and what lives on the 5 to 20 year horizon.

| Clock | Status | Examples |
| --- | --- | --- |
| **Clock 1: Operating today (2026)** | Running or open to build now | CSU ALEPH (`0.85 PW`, `30 fs`), NIF/LLNL repeated ignition (`8.6 MJ` April 2025 record), W7-X (`43 s`), EAST (`1,066 s`), PPPL MUSE permanent-magnet stellarator (`<$60k` 2022 USD parts), `Paramak`, `OpenMC`, `build123d`, Blender, Three.js |
| **Clock 2: Piloting or standing up (2026 to 2028)** | Under construction, commissioning, or early licensing | CSU + Marvel Fusion ATLAS (`$160M`, substantial completion targeted late 2026), Xcimer Phoenix KrF laser & Athena approval, PRPA + Xcimer Dec 2026 Rawhide `400 MW` evaluation MOU, CFS SPARC (`2027` target), Helion Polaris/Orion, NRC proposed `10 CFR Part 30` rulemaking |
| **Clock 3: Horizon vision (2031 to 2046)** | Open physics and engineering challenges | Net-electric grid plants (`50` to `500 MWe`), dry-cooled $\text{sCO}_2$ + Direct Energy Conversion, `10 Hz` sub-dollar target factories, N+1 multi-chamber multiplexing (`>= 92%` availability goal), `1 to 10 MWe` advanced-fuel Micro Units |

## Live surfaces

| Surface | Link | What lives there |
| --- | --- | --- |
| **Interactive 3D Explorer** | [colorado-startups.github.io/fusion-reactor](https://colorado-startups.github.io/fusion-reactor/) | Orbit, explode, switch 3 designs and 3 confinement cores in your browser |
| **Project Board** | [Project #66 ("Fusion Reactor")](https://github.com/orgs/Colorado-Startups/projects/66) | Session-sized mini-plans for features and improvements (`Ideas`, `Next`, `Doing`, `Done`) |
| **GitHub Discussions** | [Discussions](https://github.com/Colorado-Startups/fusion-reactor/discussions) | Welcome (`#5`), Architecture (`#6`), Research Watch (`#7`), 3D/CAD Showcase (`#8`) |
| **GitHub Issues** | [Issues](https://github.com/Colorado-Startups/fusion-reactor/issues) | Bounded bugs, fact corrections, and quick fixes (`#9` to `#12`) |
| **Wiki** | [Wiki](https://github.com/Colorado-Startups/fusion-reactor/wiki) | Visual onboarding, research atlas, and architecture guide (`wiki/`) |
| **Corridor Anchor** | [plasma-prairie.coloradostartups.org](https://plasma-prairie.coloradostartups.org) | Northern Colorado's laser fusion corridor |

## Repository map

| Folder | Role |
| --- | --- |
| [`00_project_system/`](00_project_system/) | Task protocol and live work ledger (`tasks.md`) |
| [`01_vision/`](01_vision/) | [Architecture](01_vision/architecture.md), [Three-Clock roadmap](01_vision/three_clock_roadmap.md), [global research atlas](01_vision/research_atlas.md), and [sci-fi inspirations](01_vision/scifi_inspirations.md) |
| [`02_challenges/`](02_challenges/README.md) | Ten open fusion physics and engineering challenges (`CH-01` to `CH-10`) |
| [`03_hardware/`](03_hardware/environment.yml) | Parametric `Paramak`, `build123d`, `OpenMC`, and `conda-forge` environment starters |
| [`04_tools/`](04_tools/) | Standard-library voice lint and integrity/ink-floor gates |
| [`05_3d_vision/`](05_3d_vision/README.md) | Headless Blender procedural scene scripts and provenance log (`Meshy` deferred per ToS 2.6) |
| [`viewer/`](viewer/index.html) & [`wiki/`](wiki/Home.md) | [Offline Three.js 3D Explorer](https://colorado-startups.github.io/fusion-reactor/) (`#001970` + Alpenglow) and visual wiki |

## Community & corridor anchor

- **Corridor Anchor:** [plasma-prairie.coloradostartups.org](https://plasma-prairie.coloradostartups.org) (`Colorado-Startups/plasma-prairie`, Fort Collins, Loveland, Windsor, and Greeley).
- **Sister Project:** [Colorado-Startups/photonic-computer](https://github.com/Colorado-Startups/photonic-computer) (Photonic Computer, Photon Mountain, about 50 miles south on I-25; Brand Decision 152).
- **Contribute:** Read [`CONTRIBUTING.md`](CONTRIBUTING.md), enable hooks with `git config core.hooksPath .githooks`, and sign commits with `git commit -s`.
- **Security:** Report suspected leaks or vulnerabilities privately via [`SECURITY.md`](SECURITY.md).

## Licensing

Everything owned by Colorado Startups in this repository is dedicated to the public domain under **CC0 1.0** ([`LICENSE`](LICENSE)), and code is dual-licensed **CC0 1.0 OR 0BSD** ([`LICENSES/0BSD.txt`](LICENSES/0BSD.txt)). Third-party exceptions are documented in [`LICENSING.md`](LICENSING.md).

---

a Colorado Startups project
A joint effort with Colorado Compute
