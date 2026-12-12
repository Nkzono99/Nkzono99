Plasma and space-environment simulations: lunar surface charging, photoelectron sheaths,
charged dust and regolith grains, and the tools I use to run them on HPC systems with AI agents.

Kobe University, CS12 Lab · [Lab website](https://www.lab.kobe-u.ac.jp/csi-usui/)

## Projects in development

<!-- projects:start -->
### Simulation codes

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [sheath-model](https://github.com/Nkzono99/sheath-model) | Python solver for the Zhao et al. lunar photoelectron sheath model, including Type A/B/C semianalytic branches. | Fortran | [v0.5.0](https://github.com/Nkzono99/sheath-model/releases/tag/v0.5.0) | 2026-12-11 |
| [vdist-solver-fortran](https://github.com/Nkzono99/vdist-solver-fortran) | Velocity distribution solver for python written in Fortran | Fortran | [v1.9.0](https://github.com/Nkzono99/vdist-solver-fortran/releases/tag/v1.9.0) | 2026-12-11 |
| [GRAIN](https://github.com/Nkzono99/GRAIN) | GRAIN — Granular Regolith Assembly and Interaction Numerics. 3D DEM for regolith grain packings. | Fortran | [v0.5.0](https://github.com/Nkzono99/GRAIN/releases/tag/v0.5.0) | 2026-12-11 |
| [BEACH](https://github.com/Nkzono99/BEACH) | BEACH (BEM + Accumulated CHarge): a Fortran-based surface-charging and test-particle simulator with Python post-processing tools. | Fortran | [v4.6.1](https://github.com/Nkzono99/BEACH/releases/tag/v4.6.1) | 2026-12-10 |
| [tribocharging-fortran](https://github.com/Nkzono99/tribocharging-fortran) | Fortran 2008 library for contact (triboelectric) charging of insulating grains, usable from DEM, BEM and particle-tracking codes. | Fortran | [v0.3.0](https://github.com/Nkzono99/tribocharging-fortran/releases/tag/v0.3.0) | 2026-12-06 |

### Analysis tools

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [sopran](https://github.com/Nkzono99/sopran) | Satellite Observation Package for Retrieval, Analysis, and Navigation | Python |  | 2026-12-04 |
| [emout](https://github.com/Nkzono99/emout) | A Python library for loading, analyzing, and visualizing EMSES simulation output files. | Python | [v2.23.1](https://github.com/Nkzono99/emout/releases/tag/v2.23.1) | 2026-11-05 |

### Research workflow with AI agents

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [literature-graph-map](https://github.com/Nkzono99/literature-graph-map) | テーマ別の論文比較表と関係図をまとめる文献マップ | Python |  | 2026-12-11 |
| [runops](https://github.com/Nkzono99/runops) | A run management CLI for Slurm-based HPC simulations, supporting parameter surveys, provenance tracking, multi-simulator adapters, and run-centric analysis workflows. | Python | [v2.14.0](https://github.com/Nkzono99/runops/releases/tag/v2.14.0) | 2026-12-11 |
| [paperops](https://github.com/Nkzono99/paperops) | Write a research paper with an AI agent: the agent drafts claims, figures and text, and the author's edits become style rules. | Python | [v2.8.1](https://github.com/Nkzono99/paperops/releases/tag/v2.8.1) | 2026-12-11 |
| [hubops](https://github.com/Nkzono99/hubops) | An agent workspace for running research projects (runops simulations, obsops analyses) and their papers | Python | [v0.10.0](https://github.com/Nkzono99/hubops/releases/tag/v0.10.0) | 2026-12-11 |
| [obsops](https://github.com/Nkzono99/obsops) | Project harness for satellite observation data analysis with AI agents | Python |  | 2026-12-02 |
| [unwrite](https://github.com/Nkzono99/unwrite) | Unwrite AI-written paper drafts into paragraph memos and a commented manuscript skeleton (Claude Code plugin) | Python | [v0.1.0](https://github.com/Nkzono99/unwrite/releases/tag/v0.1.0) | 2026-11-25 |

### Fortran / HPC libraries

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [ohhelp2](https://github.com/Nkzono99/ohhelp2) | Independent OhHelp v2 line for MPI particle-in-cell load balancing | C | [v2.5.0](https://github.com/Nkzono99/ohhelp2/releases/tag/v2.5.0) | 2026-12-11 |
| [finbound](https://github.com/Nkzono99/finbound) | Internal boundary processing library for Fortran. | Fortran | [v0.7.2](https://github.com/Nkzono99/finbound/releases/tag/v0.7.2) | 2026-12-09 |
| [ewald2p-recip](https://github.com/Nkzono99/ewald2p-recip) | Fortran library for the reciprocal-space part of the neutral 2-periodic Ewald sum for Coulomb point charges. | Fortran |  | 2026-03-19 |
| [futils](https://github.com/Nkzono99/futils) | Utility library for Fortran. | Fortran |  | 2025-05-02 |

### Other recent work

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [DRIFT](https://github.com/Nkzono99/DRIFT) | DRIFT (Dust Release, Impact, and Flight Tracker): a forward test-particle simulator for charged dust, with a Fortran MPI core and a Python workflow for fields, charging and release inputs. | Python | [v0.2.0](https://github.com/Nkzono99/DRIFT/releases/tag/v0.2.0) | 2026-12-11 |
| [transplate](https://github.com/Nkzono99/transplate) | Transparent bilingual LaTeX manuscript review desktop (transparent + translate). | TypeScript | [v0.2.21](https://github.com/Nkzono99/transplate/releases/tag/v0.2.21) | 2026-12-11 |
| [runops-index](https://github.com/Nkzono99/runops-index) | Index of simulators that runops can run: what each answers, its adapter package and how far it is verified | Python |  | 2026-12-11 |
| [profileops](https://github.com/Nkzono99/profileops) | Researcher profile registry: reconcile researchmap / ORCID / Crossref / OpenAlex / GitHub and publish a personal site, CV and sync files | Python |  | 2026-12-07 |
<!-- projects:end -->
