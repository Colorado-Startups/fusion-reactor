# Reactor Core Parametric Definitions (`Paramak` / `build123d`)

Parametric fusion core envelopes for all three confinement pathways on our shared dry-cooled balance-of-plant:

- **Pathway A (Flagship):** Laser IFE spherical liquid-wall FLiBe chamber (`CH-01`, `CH-03`).
- **Pathway B (Plug-In):** Compact HTS toroidal tokamak / stellarator sector (`CH-06`).
- **Pathway C (Plug-In):** Pulsed linear FRC / Z-pinch chamber (`CH-04`, `CH-06`).

## Commands

```bash
# Stdlib validation (CI default)
python3 03_hardware/reactor_core/fusion_core_paramak.py --dry-run

# Cloud / conda-forge STEP export (requires 03_hardware/environment.yml)
python3 03_hardware/reactor_core/fusion_core_paramak.py --out build/core
```
