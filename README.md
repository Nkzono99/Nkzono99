Plasma and space-environment simulations: lunar surface charging, photoelectron sheaths,
charged dust and regolith grains, and the tools I use to run them on HPC systems with AI agents.

Kobe University, CS12 Lab · [Lab website](https://www.lab.kobe-u.ac.jp/csi-usui/)

## Projects in development

<!-- projects:start -->
### Simulation codes

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [NAGI](https://github.com/Nkzono99/NAGI) | Noise-free Advection Grid Integrator: electrostatic Vlasov-Poisson solver on phase-space grids | Fortran |  | 2026-12-25 |
| [DRIFT](https://github.com/Nkzono99/DRIFT) | DRIFT (Dust Release, Impact, and Flight Tracker): a forward test-particle simulator for charged dust, with a Fortran MPI core and a Python workflow for fields, charging and release inputs. | Python | [v0.2.0](https://github.com/Nkzono99/DRIFT/releases/tag/v0.2.0) | 2026-12-25 |
| [umbra](https://github.com/Nkzono99/umbra) | UMBRA: 3-D MHD of a stellar wind around an absorbing, resistive body (the Moon) and its wake. Fortran + MPI, derived from OpenMHD. | Fortran |  | 2026-12-25 |
| [BEACH](https://github.com/Nkzono99/BEACH) | BEACH (BEM + Accumulated CHarge): a Fortran-based surface-charging and test-particle simulator with Python post-processing tools. | Fortran | [v4.10.2](https://github.com/Nkzono99/BEACH/releases/tag/v4.10.2) | 2026-12-23 |
| [GRAIN](https://github.com/Nkzono99/GRAIN) | GRAIN — Granular Regolith Assembly and Interaction Numerics. 3D DEM for regolith grain packings. | Fortran | [v0.6.0](https://github.com/Nkzono99/GRAIN/releases/tag/v0.6.0) | 2026-12-17 |
| MPIEMSES3D (private) | EMSES: 3-D particle-in-cell simulator (electromagnetic and electrostatic) for spacecraft and lunar-surface charging, parallelized with MPI and OhHelp load balancing. | Fortran |  |  |
| TALUS (private) | TetrAhedral pLasma-sUrface Simulator: 3-D electrostatic particle-in-cell on unstructured tetrahedral meshes, for the charging of dielectric and floating-conductor surfaces. | C++ |  |  |

### Theory and analytical models

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [sheath-model](https://github.com/Nkzono99/sheath-model) | Python solver for the Zhao et al. lunar photoelectron sheath model, including Type A/B/C semianalytic branches. | Fortran | [v0.15.0](https://github.com/Nkzono99/sheath-model/releases/tag/v0.15.0) | 2026-12-23 |
| [tribocharging-fortran](https://github.com/Nkzono99/tribocharging-fortran) | Fortran 2008 library for contact (triboelectric) charging of insulating grains, usable from DEM, BEM and particle-tracking codes. | Fortran | [v0.3.1](https://github.com/Nkzono99/tribocharging-fortran/releases/tag/v0.3.1) | 2026-12-17 |

### Analysis tools

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [sopran](https://github.com/Nkzono99/sopran) | Satellite Observation Package for Retrieval, Analysis, and Navigation | Python |  | 2026-12-22 |
| [emout](https://github.com/Nkzono99/emout) | A Python library for loading, analyzing, and visualizing EMSES simulation output files. | Python | [v2.24.0](https://github.com/Nkzono99/emout/releases/tag/v2.24.0) | 2026-12-13 |
| [vdist-solver-fortran](https://github.com/Nkzono99/vdist-solver-fortran) | Velocity distribution solver for python written in Fortran | Fortran | [v1.9.0](https://github.com/Nkzono99/vdist-solver-fortran/releases/tag/v1.9.0) | 2026-12-11 |

### Research workflow with AI agents

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [runops](https://github.com/Nkzono99/runops) | A run management CLI for Slurm-based HPC simulations, supporting parameter surveys, provenance tracking, multi-simulator adapters, and run-centric analysis workflows. | Python | [v2.14.1](https://github.com/Nkzono99/runops/releases/tag/v2.14.1) | 2026-12-25 |
| [hubops](https://github.com/Nkzono99/hubops) | An agent workspace for running research projects (runops simulations, obsops analyses) and their papers | Python | [v0.23.1](https://github.com/Nkzono99/hubops/releases/tag/v0.23.1) | 2026-12-22 |
| [paperops](https://github.com/Nkzono99/paperops) | Write a research paper with an AI agent: the agent drafts claims, figures and text, and the author's edits become style rules. | Python | [v2.11.0](https://github.com/Nkzono99/paperops/releases/tag/v2.11.0) | 2026-12-22 |
| [obsops](https://github.com/Nkzono99/obsops) | Project harness for satellite observation data analysis with AI agents | Python |  | 2026-12-15 |
| [literature-graph-map](https://github.com/Nkzono99/literature-graph-map) | テーマ別の論文比較表と関係図をまとめる文献マップ | Python |  | 2026-12-11 |
| [runops-index](https://github.com/Nkzono99/runops-index) | Index of simulators that runops can run: what each answers, its adapter package and how far it is verified | Python |  | 2026-12-11 |
| [unwrite](https://github.com/Nkzono99/unwrite) | Unwrite AI-written paper drafts into paragraph memos and a commented manuscript skeleton (Claude Code plugin) | Python | [v0.1.0](https://github.com/Nkzono99/unwrite/releases/tag/v0.1.0) | 2026-11-25 |

### Fortran / HPC libraries

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [ohhelp2](https://github.com/Nkzono99/ohhelp2) | Independent OhHelp v2 line for MPI particle-in-cell load balancing | C | [v2.7.2](https://github.com/Nkzono99/ohhelp2/releases/tag/v2.7.2) | 2026-12-25 |
| [finbound](https://github.com/Nkzono99/finbound) | Internal boundary processing library for Fortran. | Fortran | [v0.7.2](https://github.com/Nkzono99/finbound/releases/tag/v0.7.2) | 2026-12-09 |
| [ewald2p-recip](https://github.com/Nkzono99/ewald2p-recip) | Fortran library for the reciprocal-space part of the neutral 2-periodic Ewald sum for Coulomb point charges. | Fortran |  | 2026-03-19 |
| [futils](https://github.com/Nkzono99/futils) | Utility library for Fortran. | Fortran |  | 2025-05-02 |

### Applications

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [transplate](https://github.com/Nkzono99/transplate) | Transparent bilingual LaTeX manuscript review desktop (transparent + translate). | TypeScript | [v0.2.57](https://github.com/Nkzono99/transplate/releases/tag/v0.2.57) | 2026-12-22 |

### Other recent work

| Repository | Description | Language | Release | Last push |
|---|---|---|---|---|
| [talus](https://github.com/Nkzono99/talus) | Distributed 3D tetrahedral electrostatic PIC with dielectric surface charging and particle-aware MPI load balancing | C++ | [v0.4.0](https://github.com/Nkzono99/talus/releases/tag/v0.4.0) | 2026-12-25 |
| [profileops](https://github.com/Nkzono99/profileops) | Researcher profile registry: reconcile researchmap / ORCID / Crossref / OpenAlex / GitHub and publish a personal site, CV and sync files | Python |  | 2026-12-17 |
<!-- projects:end -->
