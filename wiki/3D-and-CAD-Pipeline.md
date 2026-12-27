# 3D and CAD Pipeline (`$0` Spend)

Every CAD, neutronics, and 3D asset uses open tools compatible with `CC0 1.0`. Paid Meshy credits are deferred per `Brand` ToS 2.6.

| Tool | Folder | Output |
| --- | --- | --- |
| **`Paramak` / `build123d`** | `03_hardware/reactor_core/`, `03_hardware/mechanical_cad/` | Millimeter-scaled STEP / STL |
| **`OpenMC`** (`conda-forge`) | `03_hardware/simulation/` | `TBR` + nuclear heating (`environment.yml`) |
| **`Blender 4.x`** | `05_3d_vision/blender/` | `#001970` + Alpenglow GLB scenes |
| **Vendored `Three.js` `0.170.0`** | `viewer/` | Offline interactive browser explorer (zero CDNs) |

All assets are logged in [`05_3d_vision/provenance.json`](https://github.com/Colorado-Startups/fusion-reactor/blob/main/05_3d_vision/provenance.json).
