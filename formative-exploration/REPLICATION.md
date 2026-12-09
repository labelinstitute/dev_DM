# Reproduction instructions

## Software and execution

Python 3.13.5 and a C++17 compiler were used for the fresh verification (Debian C++ 14.2.0). The Python package versions are pinned in `requirements-reproduction.txt`. From the project root:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-reproduction.txt
python reproduce.py
```

This regenerates ten figures and two comparison tables using archived numerical results, exporting them to `regenerated_figures/` and `regenerated_comparisons/`. The master program uses a disposable copy, so manuscript figures and original CSVs remain unchanged. To run all simulations at original sample sizes first, use `python reproduce.py --fresh`. This requires `c++` on PATH and exports additional fresh simulation outputs. Runtime may be substantial; compiler and library differences can affect random streams. Individual simulation commands below overwrite archived files, so use them only in a disposable copy.

## Simulation source and output inventory

| Source | Archived output | Command (from project root) |
|---|---|---|
| `network_sim.py` | `network_sim.csv` | `python network_sim.py` |
| `replicate_network.cpp` | `network_replication.csv` | `g++ -O3 -std=c++17 replicate_network.cpp -o /tmp/replicate_network && /tmp/replicate_network > network_replication.csv` |
| `replication/choice_set_original/sim.cpp` | `replication/choice_set_original/results.csv` | `g++ -O3 -std=c++17 replication/choice_set_original/sim.cpp -o /tmp/choice_sim && /tmp/choice_sim > replication/choice_set_original/results.csv` |
| `replication/welfare_original/sim.cpp` | `replication/welfare_original/results.csv` | `g++ -O3 -std=c++17 replication/welfare_original/sim.cpp -o /tmp/welfare_sim && /tmp/welfare_sim > replication/welfare_original/results.csv` |
| `replication/welfare_original/robust.cpp` | `replication/welfare_original/robust.csv` | `g++ -O3 -std=c++17 replication/welfare_original/robust.cpp -o /tmp/welfare_robust && /tmp/welfare_robust > replication/welfare_original/robust.csv` |
| `replication/independent_supplementary/replicate.cpp` | `replication/independent_supplementary/replication.csv` | `g++ -O3 -std=c++17 replication/independent_supplementary/replicate.cpp -o /tmp/supp_rep && /tmp/supp_rep > replication/independent_supplementary/replication.csv` |

## Figure and comparison sources

| Source | Output |
|---|---|
| `plot_formation.py` | `formation_mechanism.pdf` |
| `plot_network.py` | `network_finite_horizon.pdf` (uses `network_sim.csv`) |
| `plot_recovery.py` | `section5_recovery.pdf` |
| `reconstruct_figures.py` | `opportunity_graph.pdf`, `section3_development.pdf`, `section3_networks.pdf`, `section3_regimes.pdf`, `section3_reversal.pdf`, `section3_welfare.pdf`, `section4_star.pdf` |
| `reconstruct_comparisons.py` | Network and supplementary comparison CSVs |

The formation and network plotting scripts are original. The original recovery plotting script was updated in version 42 solely to relabel the exposure exponent from alpha to nu. The other seven plotting sources were reconstructed from the equations, graph definitions, archived simulation data and reference figures; no plotted numerical values were digitized from the PDFs. The original figure PDFs remain the manuscript reference files, except that the recovery diagram was regenerated in version 42 with its revised axis notation. The archived and freshly regenerated recovery diagrams in the master archive were updated from the same analytical plotting script. Version 41 retains the earlier version. Reconstructed figures reproduce the substantive content but have minor graphical differences. Both comparison-generation paths were reconstructed. `resume.py` is an optional recovered script for the interrupted critical-memory network run.

## Numerical verification and qualifications

The independent network C++ implementation draws directly from the transition distribution, rather than sampling neighbor proposals and acceptance separately. It checks total reinforcement, welfare decomposition and the no-decay welfare identity. The original and independent simulations each have 36 configurations, 1,000 trajectories per configuration and two recorded horizons (72 rows). The original `rank_c` uses argmax with ties assigned to the center, while the independent version uses strict ranking; those 72 comparisons are diagnostic, not identical estimands in the presence of ties. The plotted consumption shares and welfare do not use this metric.

The supplementary independent replication contains 40 configurations and 70,000 histories. Run `python verify_archived_replication.py` to summarize the archived diagnostics. The six undefined supplementary standardized differences have zero combined standard errors.

### Fresh simulation verification (version 39)

All six simulation programs completed at their original sample sizes. The initial `reproduce.py --fresh` invocation hit the execution limit after 34 of 36 network configurations. The two remaining configurations were completed with the original `resume.py`; the five C++ programs were compiled with `c++ -O3 -std=c++17` and run separately. All figure and comparison generation scripts were then executed on the fresh data. This verifies all stages, not a single uninterrupted master invocation. Original source and reference files were preserved.

| Output | Rows | Maximum absolute numeric difference (keyed) | Byte-identical |
|---|---:|---:|---|
| `network_sim.csv` | 72 | 0 | Yes |
| `network_replication.csv` | 72 | 0 | No |
| `replication/choice_set_original/results.csv` | 30 | 9.99981347727e-15 | No |
| `replication/welfare_original/results.csv` | 124 | 4.45510295e-15 | No |
| `replication/welfare_original/robust.csv` | 192 | 1.801225835e-15 | No |
| `replication/independent_supplementary/replication.csv` | 40 | 9.99200722163e-15 | No |

Fresh comparison tables: 576 network z-statistics (maximum absolute z 2.511106093563964, maximum change from archived z 0); 180 supplementary comparisons, 174 defined (maximum absolute z 2.576058619853809, maximum change from archived z 1.065669774646949e-11). The six undefined entries have zero combined standard errors. Rank-c tie qualification remains.

Environment: Python 3.13.5; c++ (Debian 14.2.0-19) 14.2.0. Python dependencies are recorded in requirements-reproduction.txt.

Fresh figures were generated using the same validated plotting scripts as v38. Reference PDFs remain unchanged; reconstructed plots are not claimed pixel-identical.

All stages were executed, but a single uninterrupted master invocation was not completed within the execution limit. This is numerical simulation verification, not empirical evidence or a certification of journal data-and-code compliance.
