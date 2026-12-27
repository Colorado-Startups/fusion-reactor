# CH-10: Reproducible Open Digital Twin and Cloud CI Pipeline

**Clock:** Clock 1/2 | **Track:** Open Software / CI | **Designs:** All three designs

## Problem Statement

Commercial fusion startups keep CAD, neutronics, and plasma-simulation pipelines behind proprietary walls. To let anyone in the world iterate on a single shared open reactor, changing one dimension (say, blanket thickness) should automatically regenerate CAD, verify `TBR >= 1.15`, and update the 3D browser explorer in CI at `$0` spend.

## Current State

- **All core tools are open source today (Clock 1):** `Paramak`, `BLUEMIRA`, `build123d`, `FreeCAD`, `DAGMC`, `OpenMC`, `FESTIM`, `WarpX`, `Smilei`, `DESC`, `Blender`, and `Three.js`.
- **Packaging reality:** `build123d` installs via pinned `pip` wheels on Linux Python `3.11`; `OpenMC` and `Paramak` require **`conda-forge`** (`micromamba` / `conda`) for C++, OpenCASCADE, and HDF5 libraries.
- **Local laptop constraint:** Heavy neutronics, CAD booleans, and Blender Cycles renders belong in cloud CI (`.github/cloud-test.json` and `conda-forge` runners), never on thin laptops.

## Target Goal

- One reproducible `conda-forge` environment (`03_hardware/environment.yml`) powering automated cloud smoke tests:
  `Paramak` + `build123d` -> `STEP`/`STL`/`h5m` -> `OpenMC` (`TBR`) -> `FESTIM` -> `Blender` `GLB` -> `viewer/`.

## How to Contribute

- Help wire the `micromamba` / `conda-forge` smoke-test job tracked in our bounded off-board CI Issues.
- Add deterministic unit tests validating parameter bounds, mass balance, and schema parity across starter scripts.
