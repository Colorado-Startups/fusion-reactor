# 3D Vision Pipeline & Provenance

This folder tracks concept geometry, headless Blender procedural scenes, and provenance metadata for the three Fusion Reactor designs.

## Approved open-source community tools

| Tool | Purpose | License Compatibility |
| --- | --- | --- |
| **Blender** (`blender/generate_reactor_scenes.py`) | Procedural `#001970` + Alpenglow reactor chambers, dry coolers, GLB exports | `CC0 1.0` outputs |
| **`Paramak` / `build123d` / FreeCAD** (`03_hardware/`) | Parametric, Git-diffable CAD (STEP/STL) | `CC0 1.0` outputs |
| **`OpenMC` / `FESTIM`** (`03_hardware/simulation/`) | Monte Carlo neutronics & tritium permeation (`conda-forge`) | `CC0 1.0` outputs |
| **Open-weight AI 3D** (`TRELLIS.2`, `Hunyuan3D`) | Community concept shells with explicit AI disclosure | Check model card allows CC0 redistribution |

## Note on Meshy Pro

Colorado Startups maintains a Meshy Pro subscription for brand artwork (`Colorado-Startups/brand` `art/LICENSES.md`). Per Meshy ToS 2.6 ("Brand art only"), this repository uses **100% open procedural tooling (`Blender`, `build123d`, `Paramak`, `OpenMC`, vendored `Three.js`)** at `$0` extra spend. Paid Meshy credits are deferred unless ToS scope is explicitly expanded.

## Provenance rule

Every new 3D or CAD asset must be logged in `05_3d_vision/provenance.json` with `asset`, `tool`, `license`, `ai_generated`, and `source_notes`. `04_tools/check_repo_integrity.py` validates this schema in CI.
