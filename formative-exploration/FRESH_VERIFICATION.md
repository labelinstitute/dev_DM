# Version 39 fresh simulation verification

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
