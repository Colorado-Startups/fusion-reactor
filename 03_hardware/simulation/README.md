# Neutronics and Tritium Breeding Simulation (`OpenMC`)

Starter `OpenMC` 14.1 MeV D-T spherical shell model scoring Tritium Breeding Ratio (`TBR >= 1.15` conceptual goal) and nuclear heating across a flowing FLiBe ($\text{Li}_2\text{BeF}_4$) blanket and low-activation RAFM/tungsten shield (`CH-03`, `CH-05`, `CH-10`).

## Environment note

`OpenMC` and `Paramak` require `conda-forge` libraries (OpenCASCADE, HDF5, nuclear data). Do **not** install them with bare `pip install openmc`. Use `03_hardware/environment.yml`:

```bash
# Stdlib parameter validation (CI default)
python3 03_hardware/simulation/openmc_neutronics_starter.py --dry-run

# Full Monte Carlo run (requires conda-forge openmc + ENDF nuclear data)
python3 03_hardware/simulation/openmc_neutronics_starter.py --run
```
