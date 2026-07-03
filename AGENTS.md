# AGENTS.md

## Cursor Cloud specific instructions

This repository is **CVSSjs**, a zero-dependency, purely client-side CVSS (Common Vulnerability Scoring System) Base Score Calculator. It is static HTML/CSS/JS with **no package manager, no build step, no automated tests, and no backend/database**.

- **App files**: `index.html` + `cvss.js` + `cvss.css` at the repo root are the CVSS **v3.1** calculator. The `3.0/` directory is a parallel CVSS **v3.0** calculator.
- **Run (dev)**: serve the repo root with any static file server, e.g. `python3 -m http.server 8000` (Python 3 is preinstalled). Then open `http://localhost:8000/` for v3.1 and `http://localhost:8000/3.0/` for v3.0. The page also works when opened directly via `file://`, but a static server is preferred for browser testing.
- **Build**: none — files are served as-is.
- **Tests**: none exist in the repo.
- **Lint**: no local linter config. The only CI check is GitHub CodeQL security analysis (`.github/workflows/codeql-analysis.yml`); it runs in CI and needs no local setup.
- **Manual testing tip**: the calculator computes reactively as you click metric options; the resulting Base Score, severity, and vector string appear in the bottom "SEVERITY SCORE VECTOR" row and the vector is also mirrored into the URL hash.
