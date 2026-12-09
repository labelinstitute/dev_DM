# How Environments Shape Preferences

**Formative Exploration and the Persistence of Early Disadvantage**  
Isabelle Brocas, University of Southern California

This repository contains the simulation and reproduction materials accompanying the theoretical manuscript (December 2026 submission version). It contains simulated numerical results, not empirical participant data. The manuscript is not included.

## Reproduce the figures and comparisons

From the repository root, using Python 3.13 (verified with 3.13.5):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-reproduction.txt
python reproduce.py
python verify_archived_replication.py
```

On Windows PowerShell, activate the environment using `.venv\Scripts\Activate.ps1` instead. The default run reconstructs ten figure files (five main figures, including two files for Figure 1, and four Supporting Information figures) and two numerical comparison tables using archived simulation outputs. The original reference files are preserved. Generated files are written to `regenerated_figures/` and `regenerated_comparisons/`.

To rerun the six simulation programs at their original sample sizes before generating the figures and comparisons, install a C++17 compiler available as `c++` and run:

```bash
python reproduce.py --fresh
```

This can be computationally expensive. The program works on a disposable copy and writes fresh outputs to directories ending in `_fresh`. The individual simulation commands, file inventory, software environment, and numerical verification results are documented in [REPLICATION.md](REPLICATION.md). See also [FRESH_VERIFICATION.md](FRESH_VERIFICATION.md) for the earlier full-size simulation verification, completed in separate stages rather than one uninterrupted master run.

## Repository contents

| Path | Contents |
|---|---|
| `network_sim.py`, `replicate_network.cpp` | Original and independent network simulations |
| `replication/` | Choice-set and welfare simulations, independent replication, and associated output CSVs |
| `network_sim.csv`, `network_replication.csv` | Archived network simulation results |
| `network_replication_comparison.csv` | Network replication diagnostics |
| `figures/` | Reference figure PDFs used by the manuscript and Supporting Information |
| `plot_*.py`, `reconstruct_figures.py` | Figure-generation scripts |
| `reconstruct_comparisons.py` | Reconstruction of numerical comparison tables |
| `regenerated_figures*/`, `regenerated_comparisons*/`, `regenerated_simulations_fresh/` | Saved outputs from reproduction and fresh simulation verification |
| `reproduce.py`, `verify_archived_replication.py` | Master reproduction program and archived diagnostics |
| `requirements-reproduction.txt` | Pinned Python dependencies |

## Figure inventory

| Manuscript location | Reference PDF (in `figures/`) |
|---|---|
| Figure 1A | `formation_mechanism.pdf` |
| Figure 1B | `opportunity_graph.pdf` |
| Figure 2 | `section3_development.pdf` |
| Figure 3 | `section4_star.pdf` |
| Figure 4 | `section3_welfare.pdf` |
| Figure 5 | `section5_recovery.pdf` |
| SI: discovery networks | `section3_networks.pdf` |
| SI: preference reversal | `section3_reversal.pdf` |
| SI: dynamical regimes | `section3_regimes.pdf` |
| SI: finite-horizon network simulations | `network_finite_horizon.pdf` |

Seven plotting scripts were reconstructed from the mathematical expressions, graph definitions and numerical outputs; minor graphical differences from the reference PDFs remain. No numerical data were digitized from the figures. The numerical checks and the distinction between archived and freshly simulated results are documented in REPLICATION.md. The two independent implementations of the network simulation treat ties differently for the center-ranking diagnostic; see that document for details.

## Citation

Brocas, Isabelle. *How Environments Shape Preferences: Formative Exploration and the Persistence of Early Disadvantage*. Replication materials, December 2026 submission version.

The citation metadata is also provided in `CITATION.cff`. Publication details and an archival DOI can be added when available.
