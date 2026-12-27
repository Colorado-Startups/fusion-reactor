# Tasks

*Canonical work ledger for Fusion Reactor. Features and improvements will live as mini-plan cards on the public Fusion Reactor Org Project Board (`Ideas`, `Next`, `Doing`, `Done`). Bounded bugs, errors, and quick fixes live in [GitHub Issues](https://github.com/Colorado-Startups/fusion-reactor/issues) (off-board). Lifecycle: [`task_protocol.md`](task_protocol.md).*

```mermaid
%%{init: {"theme":"base","themeVariables":{"primaryColor":"#FEF0E9","primaryTextColor":"#001970","primaryBorderColor":"#001970","lineColor":"#001970","textColor":"#001970"}}}%%
flowchart LR
  W1["Wave 1: PR #1<br/>Foundation & CI"] --> W2["Wave 2: PR #2<br/>Vision & CH-01..10"]
  W2 --> W3["Wave 3: PR #3<br/>CAD / OpenMC / Blender"]
  W3 --> W4["Wave 4: PR #4<br/>3D Explorer & Wiki"]
  W4 --> W5["Wave 5: Board, Discussions,<br/>Issues & Cross-Link PR"]
```

## Wave plan

| Wave | Scope | Status |
| --- | --- | --- |
| **Wave 1 (PR #1)** | Foundation, `CC0 1.0` / `0BSD` licensing, `fc-*` hooks, integrity gate, Bastion CI, ruleset `#30639608` | Done (`6cb2c42`) |
| **Wave 2 (PR #2)** | `01_vision/` (laser-first multi-pathway architecture, 3 designs, Three Clocks, dated global research atlas, sci-fi archive) and `02_challenges/CH-01..CH-10` | Done (`eb834be`) |
| **Wave 3 (PR #3)** | `03_hardware/` (`Paramak`, `build123d`, `OpenMC`, `conda-forge` `environment.yml`) and `05_3d_vision/` Blender starter + `cloud-test.json` wiring | Done (`d1ef137`) |
| **Wave 4 (PR #4)** | Vendored Three.js `0.170.0` interactive 3D explorer (`viewer/`), 7 visual pages (`wiki/`), `pages.yml`, `wiki.yml`, live browser verification | In progress |
| **Wave 5 (PR #5 + cross-link)** | Public Org Project Board (12 cards), 4 Discussions, 4 off-board bounded Issues, live link updates, and `Colorado-Startups/fusion-canyon` cross-link PR | Pending |
