# Fusion Reactor: Agent Instructions

Canonical guide for AI coding agents and automated contributors working in `Colorado-Startups/fusion-reactor`. [`CLAUDE.md`](CLAUDE.md) points here.

## Precedence

| Rule | Winner |
| --- | --- |
| House rules | Writing, gates, delegation, keys, and compute spend |
| Repo truth | `01_vision/three_clock_roadmap.md` and `LICENSING.md` win over older notes |
| Voice | Zero em dashes and zero spaced en dashes everywhere |

## Core rules (non-negotiable)

1. **No em dashes, ever.** Replace with commas, semicolons, periods, or parentheses. Spaced en dashes are blocked too.
2. **Never invent a figure, institution, status, or quote.** Cite a dated primary source or label the number a goal, arithmetic derivation, or horizon target.
3. **Keep the three clocks apart.** Clock 1 (operating today, `2026`), Clock 2 (piloting or standing up, `2026` to `2028`), and Clock 3 (`5` to `20` year horizon, `2031` to `2046`) never blur.
4. **Plasma Prairie place and honesty guardrails (Brand `v6.1.0`, Decisions 152 and 153).**
   - Plasma Prairie is named for the Front Range shortgrass prairie and plasma/fusion energy (the former canyon disclaimer was retired in Brand Decision 152).
   - State clearly on every top-level surface that **no laser fusion machine puts electricity on a grid today**.
   - Write `NLR (formerly NREL)` on first reference.
   - Keep CSU + Marvel Fusion **ATLAS** at `$160M` (May/Nov 2026 releases) with `"substantial completion"` wording, never `"operating"`.
   - Describe **PRPA + Xcimer Dec 2026** Rawhide `400 MW` as an `"evaluation MOU"`, not a construction or PPA commitment.
   - Never write banned unattributed superlatives (`"leads"`, `"first"`, `"world class"`, `"world's first"`).
5. **Navy ink floor and Alpenglow palette.** `#001970` is the darkest ink anywhere in `viewer/`, `05_3d_vision/blender/`, and Mermaid diagrams. Never use `#000`, `#000000`, `#000f`, `rgb(0,0,0)`, `black`, or `#131A33`. Use Plasma Prairie Alpenglow (`#FEF0E9` mist, `#FF9B5A` glow, `#D26600` mark, `#9A4901` WCAG AA ink) plus Gold (`#F2B233` / `#8A6212`) and Violet (`#7B5CFF` / `#5636D6`).
6. **Required footer lines.** Every public landing surface (`README.md`, `viewer/index.html`, `wiki/Home.md`) ends with `"a Colorado Startups project"` followed by `"A joint effort with Colorado Compute"`. Never call them a coalition or merge their marks.
7. **Cloud-first compute and `$0` spend.** Keep heavy `build123d`, `Paramak`, `OpenMC`, and Blender Cycles jobs off local laptops; use `.github/cloud-test.json` and `03_hardware/environment.yml` (`conda-forge` for `OpenMC`/`Paramak`). Defer paid Meshy credits per `Brand` ToS 2.6. Spend `$0` across all lanes.

## Work tracking split

| Item | Where it lives | Content rule |
| --- | --- | --- |
| **Features & improvements** | Org Project Board (`Ideas`, `Next`, `Doing`, `Done`, `Priority: P0-P3`) | Session-sized mini-plans: outcome, scope and non-goals, dependencies, acceptance checks |
| **Bugs, errors, quick fixes** | GitHub Issues (off-board) | Bounded reproduction or evidence, expected vs actual, acceptance |
| **Open vision & research debate** | GitHub Discussions | Announcements, Ideas, Q&A, Show and tell |

## Git and pull requests

- Work on a dedicated branch off `origin/main` and sign off every commit (`git commit -s`, DCO).
- Enable local hooks once per clone: `git config core.hooksPath .githooks`.
- Never push directly to `main`, force-push, use `--no-verify`, or commit secrets.
- Every pull request passes `ci / ci-ok`, `voice-check`, `secret scan`, and `DCO`, plus 1 fresh independent AI review at pinned head SHA before squash merge (`--match-head-commit <sha>`).
- Never hang on `gh pr checks --watch`; poll via `gh pr view <pr> --json statusCheckRollup`.

## Commands

| Task | Command |
| --- | --- |
| Voice lint self-test | `python3 04_tools/voice_lint.py --self-test` |
| Integrity & navy-floor check | `python3 04_tools/check_repo_integrity.py --self-test && python3 04_tools/check_repo_integrity.py` |
| Voice hook self-test | `bash .claude/hooks/fr-check-voice.sh --self-test` |
| Bypass guard self-test | `bash .claude/hooks/fr-guard-bypass.sh --self-test` |
| Pre-commit self-test | `bash .githooks/pre-commit --self-test` |
| Cloud jobs | `gh workflow run cloud-test.yml --ref <branch> -f script=<name>` |
