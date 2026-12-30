# Three-Clock Roadmap

Credibility is Plasma Prairie's strongest asset. We never blur what runs today with what is piloting now or what belongs on the 5 to 20 year horizon. **No laser fusion machine or commercial fusion plant puts electricity on any grid today.**

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FEF0E9","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  C1["Clock 1: Operating Today (2026)<br/>CSU ALEPH · NIF 8.6 MJ · W7-X 43 s<br/>EAST 1,066 s · PPPL MUSE<br/>Paramak · OpenMC · build123d"] --> C2["Clock 2: Piloting / Standing Up (2026-2028)<br/>ATLAS $160M · Xcimer Phoenix<br/>PRPA Rawhide MOU · CFS SPARC<br/>Helion Orion · NRC Part 30 rule"]
  C2 --> C3["Clock 3: Horizon (2031-2046)<br/>50-200 MWe Modular Blocks<br/>400-500 MWe Utility Plants<br/>Dry sCO2 + DEC · 10 Hz targets<br/>1-10 MWe Micro Units"]
```

| Clock | Timeframe | What Is True | Key Proof / Milestone |
| --- | --- | --- | --- |
| **Clock 1: Operating today** | `2026` | Research lasers and tokamaks/stellarators run worldwide: CSU ALEPH (`0.85 PW`, `30 fs`), NIF/LLNL (`8.6 MJ` yield, `Q = 4.13`, April 7, 2025; over 12 repeated ignitions by mid-2026), W7-X (`43 s` triple-product record, May 2025), EAST (`1,066 s` H-mode, Jan 2025). PPPL MUSE (`<$60k` 2022 USD parts) and CTU GOLEM demonstrate accessible university plasma hardware. Open software (`Paramak`, `OpenMC`, `build123d`, `FESTIM`, `WarpX`, `Smilei`, `Blender`, `Three.js`) runs today. | This repository's parametric starters, interactive 3D explorer, and reproducible dry-run CI. |
| **Clock 2: Piloting or standing up** | `2026` to `2028` | CSU + Marvel Fusion **ATLAS** (`$160M` per May/Nov 2026 releases) targets `"substantial completion"` in late 2026. Xcimer Energy started **Phoenix** KrF operations in Denver (June 2026), received DOE **Athena** preconceptual approval, and signed a Dec 2026 **evaluation MOU** with PRPA for a `400 MW` study at Rawhide. CFS **SPARC** targets `2027` first plasma; Helion **Orion** holds state radioactive-material/air licenses (`2026`) targeting `2028`; NRC published its proposed `10 CFR Part 30` fusion rulemaking (`2026-02-26`). | Validated `OpenMC` FLiBe `TBR >= 1.15` benchmark, `build123d` STEP packs for all three designs, and open Part 30 safety dossier template. |
| **Clock 3a: 5-year horizon** | `~2031` | High-rep `1` to `10 Hz` laser-driver demonstrations (Xcimer **Vulcan** targeted `2031`), sub-dollar target manufacturing prototypes, and early `50 MWe` modular pilot-plant construction (NASEM/DOE FPP floor). | Working open-source `Modular Block` (`50 MWe`) digital twin with dry-cooled $\text{sCO}_2$ and N+1 multiplexing spec. |
| **Clock 3b: 10 to 20-year horizon** | `2036` to `2046` | Commercial `400` to `500 MWe` brownfield plants replacing retiring coal units (Rawhide, Comanche, Craig class), `1,000 MWe` multi-chamber NOAK hubs, Direct Energy Conversion on advanced fuels, and compact `1` to `10 MWe` Micro Units (all open research goals). | Complete community-designed open specification buildable from `Open Lab / Micro` to `Utility Plant`. |

## Standing honesty rules

- **No grid power today.** Every top-level surface states clearly that no laser fusion machine or commercial fusion plant puts electricity on any grid today.
- **Status verbs stay exact.** ATLAS uses `"substantial completion"`, never `"operating"`. PRPA + Xcimer Rawhide uses `"evaluation MOU"`, never `"under construction"` or `"contracted PPA"`. NRC `10 CFR Part 30` uses `"proposed rulemaking"` until finalized.
- **Company numbers stay attributed.** Funding, headcount, repetition-rate targets, and commercial dates from company releases are marked company-reported or target goals.
- **Arithmetic stays labeled.** Shot counts (`86,400` shots/day at `1 Hz`; `864,000` shots/day at `10 Hz`) and pulse comparisons say arithmetic derivation.
- **Built on the Front Range shortgrass prairie.** Plasma Prairie is named for the shortgrass prairie and plasma/fusion energy (Brand Decision 152); northern Colorado fusion facilities and future plants sit on the plain.
