# Tasks

*Canonical work ledger for Fusion Reactor. Features and improvements live as mini-plan cards on [Project Board #66 ("Fusion Reactor")](https://github.com/orgs/Colorado-Startups/projects/66) (`Ideas`, `Next`, `Doing`, `Done`). Bounded bugs, errors, and quick fixes live in [GitHub Issues](https://github.com/Colorado-Startups/fusion-reactor/issues) (off-board). Lifecycle: [`task_protocol.md`](task_protocol.md).*

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FEF0E9","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  BOARD["Project Board #66<br/>14 mini-plan cards"] --> PR["Branch + Signed Commit<br/>CI + Pinned-SHA Review"]
  ISSUES["GitHub Issues (Off-Board)<br/>#9-#12, #14-#16 bounded fixes"] --> PR
  PR --> DONE["Merged to main<br/>Pages + Wiki mirror"]
```

## Active queue ([Project Board #66](https://github.com/orgs/Colorado-Startups/projects/66))

- **1 Done (`P0`):** Foundation, Governance, CC0 1.0 Licensing, Bastion CI & 3D Explorer Launch
- **5 Next (`P0`/`P1`):** Rename Corridor Identity to Plasma Prairie Across Repo, 3D Explorer & Wiki (`P0`), Laser IFE Core v0.2 Paramak & FLiBe Chamber (`CH-01`/`CH-03`), Three-Design Dry-Cooled CAD Pack (`CH-04`), OpenMC FLiBe `TBR >= 1.15` Neutronics Benchmark (`CH-03`/`CH-10`), Clock 1 MUSE-Class Open Lab Testbed BOM & CAD (`CH-09`)
- **3 Next (`P1`/`P2`):** Standardize Hook Prefix to `fr-*` Across All 6 Coupled Call Sites (`P1`), Modular Block N+1 Shared-Driver Multiplexing Spec (`CH-07`, `P2`), Open NRC Proposed `10 CFR Part 30` Safety Dossier Template (`CH-08`, `P2`)
- **5 Ideas (`P2`/`P3`):** Sub-Dollar `10 Hz` Target Injection Spec (`CH-02`), Low-Activation RAFM/SiC First-Wall Study (`CH-05`), Plug-In HTS / `20 K` MgB2 Magnet & Cryo Module (`CH-06`), Hero 3D Concept Pack (open Blender/CAD; Meshy deferred per ToS 2.6), Reusable Regional Open-Hardware Template

## Open bounded issues (off-board)

| Issue | Scope | Labels |
| --- | --- | --- |
| [#9](https://github.com/Colorado-Startups/fusion-reactor/issues/9) | Cloud CI smoke test for `build123d` STEP/STL export | `tooling`, `mechanical-cad`, `good first issue`, `P2` |
| [#10](https://github.com/Colorado-Startups/fusion-reactor/issues/10) | Cloud `conda-forge` CI smoke test for `OpenMC` + `Paramak` FLiBe TBR benchmark | `tooling`, `simulation`, `good first issue`, `P2` |
| [#11](https://github.com/Colorado-Startups/fusion-reactor/issues/11) | Re-verify 2027 status of CSU ATLAS completion and PRPA/Xcimer Rawhide evaluation MOU | `fact-correction`, `good first issue`, `P2` |
| [#12](https://github.com/Colorado-Startups/fusion-reactor/issues/12) | Automated WCAG 2.2 AA and zero-console-error check in `pages.yml` | `viewer`, `accessibility`, `tooling`, `P2` |
| [#14](https://github.com/Colorado-Startups/fusion-reactor/issues/14) | Replace legacy corridor name references with `Plasma Prairie` in docs, viewer, and wiki | `bug`, `viewer`, `good first issue`, `P1` |
| [#15](https://github.com/Colorado-Startups/fusion-reactor/issues/15) | Eliminate minor outer laser beamline tip overlap on `utility_plant` at `14%` explode | `bug`, `viewer`, `good first issue`, `P2` |
| [#16](https://github.com/Colorado-Startups/fusion-reactor/issues/16) | Add matching underside alignment dowel sockets on `modular_block_50mw` | `bug`, `mechanical-cad`, `good first issue`, `P2` |

## Seeded GitHub Discussions

- [#5 Announcements](https://github.com/Colorado-Startups/fusion-reactor/discussions/5): Welcome to Fusion Reactor (Plasma Prairie's Open-Source Clean Energy Blueprint)
- [#6 Ideas](https://github.com/Colorado-Startups/fusion-reactor/discussions/6): Laser-First Multi-Pathway Architecture & 3 Modular Designs
- [#7 Q&A](https://github.com/Colorado-Startups/fusion-reactor/discussions/7): Global Research Watch: Colorado ATLAS/Xcimer/Rawhide & World Labs (`2026-12-27`)
- [#8 Show and tell](https://github.com/Colorado-Startups/fusion-reactor/discussions/8): 3D Vision, CAD, OpenMC Neutronics & Open Lab Builds

## Done ledger

| Date | Milestone | Outcome |
| --- | --- | --- |
| `2026-12-27` | Repository, CI & Ruleset (`PR #1`, `6cb2c42`) | Public `Colorado-Startups/fusion-reactor` initialized; Bastion CI + ruleset `#30639608` (`ci / ci-ok`, `voice-check`, `secret scan`, `DCO`) active |
| `2026-12-27` | Vision & 10 Challenges (`PR #2`, `eb834be`) | Shipped `01_vision/` (laser-first multi-pathway, 3 designs, Three Clocks, dated global research atlas, sci-fi archive) and `02_challenges/CH-01..CH-10` |
| `2026-12-27` | Hardware & 3D Starters (`PR #3`, `d1ef137`) | Shipped `environment.yml` (`conda-forge`), `Paramak`, `build123d` (mm-scaled), `OpenMC` (RAFM `wo%`), Blender starters, `provenance.json`, `.gitignore`, and `cloud-test.json` wiring |
| `2026-12-27` | 3D Explorer & Wiki (`PR #4`, `2f17164`) | Shipped vendored MIT Three.js `0.170.0` explorer (`https://colorado-startups.github.io/fusion-reactor/`, browser-verified HTTP 200 & 0 console errors) and 7 visual pages in `wiki/` |
| `2026-12-27` | Board #66, Discussions, Issues & Cross-Link (`PR #13`, `f380a58`) | Published public Project Board #66 (initially 12 cards), Discussions `#5`-`#8`, bounded Issues `#9`-`#12`, and merged `plasma-prairie#60` (`456ffb8`) |
| `2026-12-27` | Plasma Prairie Rename Plan & Closeout | Updated Board #66 to 14 unique cards (removed duplicate DraftIssue `359352992`), aligned Discussions `#5`/`#7` and homepage, opened Issues `#14`-`#16` (closed duplicate `#17`), loaded Board #8 (`#63`-`#66` Discussions, `#62`/`#67`-`#69` Issues; closed duplicate `#61`), published Wiki via `wiki.yml` (`52205943396`), and pruned merged session branches |
