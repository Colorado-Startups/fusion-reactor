# Contributing to Fusion Reactor

Thank you for helping build an open, honest, community-designed fusion reactor blueprint. Everyone follows the [Code of Conduct](CODE_OF_CONDUCT.md).

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FEF0E9","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  FORK["Fork & branch from main<br/>enable .githooks + commit -s"] --> LOCAL["Fast local checks<br/>voice_lint · integrity · hooks"]
  LOCAL --> PR["Pull Request<br/>CI + pinned-SHA review"]
  PR --> MERGE["Squash merge to main<br/>Pages & Wiki auto-update"]
```

## Ways to contribute

| Track | Folder | What helps most |
| --- | --- | --- |
| **Physics and metrology** | `01_vision/`, `02_challenges/` | Verify lab breakthroughs, sharpen equations, add dated primary sources |
| **Reactor core geometry** | `03_hardware/reactor_core/` | Improve `Paramak` parametric cores for Laser IFE, HTS Magnetic, and Pulsed FRC |
| **Mechanical CAD** | `03_hardware/mechanical_cad/` | Refine `build123d` Open Lab / Micro, Modular Block, and Utility Plant envelopes |
| **Neutronics and tritium** | `03_hardware/simulation/` | Extend `OpenMC` (`conda-forge`) FLiBe breeding, shielding, and `FESTIM` tritium scripts |
| **3D vision and web viewer** | `05_3d_vision/`, `viewer/` | Blender procedural assemblies, open-weight 3D assets (provenance required), Three.js UX and accessibility |
| **Fact checks and tooling** | `04_tools/`, `.github/` | Catch stale claims, improve CI checks, tighten provenance validation |

## Work tracking rules

- **Feature or improvement mini-plans:** track on the Fusion Reactor org Project Board (`Ideas`, `Next`, `Doing`, `Done`).
- **Bugs, fact corrections, and quick fixes:** open a GitHub Issue using one of the structured forms in `.github/ISSUE_TEMPLATE/`.
- **Architecture ideas, research papers, and 3D showcases:** post in [GitHub Discussions](https://github.com/Colorado-Startups/fusion-reactor/discussions).

## Open-source 3D and AI-disclosure policy

- Every submitted 3D model, CAD assembly, or neutronics model must be compatible with **CC0 1.0** (`LICENSING.md`).
- Record every asset in `05_3d_vision/provenance.json` with `asset`, `tool`, `license`, `ai_generated`, and `source_notes`.
- Open CAD and 3D tools (`Paramak`, `build123d`, `FreeCAD`, `OpenMC`, `Blender`) and open-weight AI 3D models are welcome when their license permits CC0 redistribution and AI generation is explicitly disclosed.

## Submitting a pull request

1. Fork and branch from `main` using a prefix (`vision/`, `challenge/`, `core/`, `cad/`, `sim/`, `viewer/`, `tooling/`, `fix/`).
2. Enable local hooks once per clone:

   ```bash
   git config core.hooksPath .githooks
   ```

3. Run local checks:

   ```bash
   python3 04_tools/voice_lint.py --self-test
   python3 04_tools/check_repo_integrity.py --self-test
   python3 04_tools/check_repo_integrity.py
   ```

4. Sign off every commit (`git commit -s`) to certify the [Developer Certificate of Origin](https://developercertificate.org/).
5. Open a pull request. Complete the PR checklist honestly.

## Honesty rules

1. Zero em dashes and zero spaced en dashes.
2. Attribute every figure to a verified dated source, or label it a goal, arithmetic derivation, or horizon target.
3. Keep Clock 1 (operating today, 2026), Clock 2 (piloting or standing up, 2026 to 2028), and Clock 3 (5 to 20 year horizon, 2031 to 2046) strictly apart.
4. Keep `"Named for the canyon, built on the plain."` and state clearly that no laser fusion machine puts electricity on a grid today.
5. Keep `#001970` as the darkest ink floor in `viewer/`, Blender scripts, and rendered diagrams.

## Licensing

Contributions enter under **CC0 1.0** for docs, specs, CAD, 3D, and physics models, and **CC0 1.0 OR 0BSD** for code. See [LICENSING.md](LICENSING.md) for third-party exceptions.
