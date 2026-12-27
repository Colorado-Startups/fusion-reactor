# CH-08: Inherent Safety and NRC 10 CFR Part 30 Licensing Dossier

**Clock:** Clock 2 | **Track:** Safety / Regulation | **Designs:** `Modular Block`, `Utility Plant`

## Problem Statement

Communities deserve verifiable, plain-English proof that a fusion plant cannot melt down like a fission core, keeps radiation and tritium strictly contained, and follows clear public licensing rules rather than opaque proprietary filings.

## Current State

- **NRC proposed rulemaking (Clock 2):** On February 26, 2026, the U.S. Nuclear Regulatory Commission published its proposed rule *"Regulatory Framework for Fusion Machines"* (`10 CFR Part 30` / `30.32(k)` byproduct-material framework, plus draft NUREG-1556 Vol. 22), implementing the ADVANCE Act of 2024 (Section 205).
- **Early state licensing benchmarks (Clock 2, 2026):** Helion Orion (Washington) received state radioactive-material and air-emission licenses mid-2026; Type One Energy (Tennessee) received a state fusion byproduct-material license in August 2026.
- **Inherent physical margin:** Zero nuclear chain reaction, minimal in-chamber fuel inventory (grams at a time), passive shutdown on power/fuel loss, and low-level activation waste pathways.

## Target Goal

- Open, `CC0 1.0` starter template aligned with proposed `10 CFR 30.32(k)` covering machine design bounds, shielding/radiation protection, tritium accounting, LLRW intruder assessments, and public real-time telemetry schemas (compatible with `Colorado-Compute/colorado-compute-campuses`).

## How to Contribute

- Map open `OpenMC` dose-rate and `FESTIM` tritium-inventory outputs into a structured Markdown safety-dossier template.
- Track final NRC rulemaking updates via Fact Correction Issues (`2-fact-correction.yml`).
