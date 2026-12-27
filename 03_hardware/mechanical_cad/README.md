# Mechanical CAD (`build123d`)

Parametric enclosures, dry-cooled supercritical $\text{CO}_2$ ($\text{sCO}_2$) bays, and interlocking pads for the three Fusion Reactor designs:

1. `open_lab_micro`: Clock 1 optical-table plasma/laser diagnostic frame (`0 MWe`, PPPL MUSE scale reference).
2. `modular_block_50mw`: `50 MWe` factory-built core bay with alignment dowels for N+1 stacking (`2` to `4x` to `200 MWe`).
3. `utility_plant_400mw`: `400` to `500 MWe` retiring-coal brownfield pad with dry air-fin cooler bays and $\text{sCO}_2$ turbine hall.

## Commands

```bash
# Stdlib validation (CI default)
python3 03_hardware/mechanical_cad/reactor_form_factors.py --dry-run

# Cloud STEP/STL build (pinned build123d==0.14.0)
gh workflow run cloud-test.yml -f script=build-cad
```
