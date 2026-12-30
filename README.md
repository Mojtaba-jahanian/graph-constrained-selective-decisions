# Graph constraints for selective decisions in binary transition tables

Research materials for *The value and limits of graph constraints for selective decisions in binary transition tables*.

When a survey records total change, it can obscure how much land entered cultivation and how much left. We ask whether both retained and newly cultivated land exceed 15% of the landscape. The decision rule abstains when compatible tables disagree or no table fits the observations.

## What the comparisons show

Across 30,000 simulated trials with 400 audited pairs, a fixed graph identified 11 additional mergers when the cell intervals stayed fixed. All 11 came from one design. Sharing the statistical error allowance changed the comparison. The fixed hybrid gained eight correct decisions, lost 419 and avoided 16 errors relative to direct cell intervals.

![Intervals for 23 cropland panels and 11 cereal panels with held-out estimates and a 15% threshold](docs/field.png)

*Figure 8. Eurostat LUCAS field observations from 2015 and 2018. Each point marks a held-out estimate. Horizontal scales differ between panels. All cropland reference labels were negative in this split. Direct intervals detected two of six positive cereal panels. Cost bounds alone detected none. The estimates are unweighted. The authors used AI assistance for plotting code.*

## Run the checks

Download the repository and extract it. Open a terminal in the directory containing this file. Use Python 3.12 in a fresh environment.

```sh
python -m pip install -r requirements.txt
python verify.py
```

The verifier extracts the [evidence archive](data/Anonymous_evidence.zip) into a temporary directory, validates the file checksums, runs three archival checks and recomputes the sensitivity analysis in Supplement S19. It needs no network access after installation.

## Find the evidence

Paths below are relative to the extracted evidence archive.

| Question | Files |
| --- | --- |
| What was simulated? | `revision/experiments/`, `benchmark/` |
| Which decisions changed? | `ablation/`, `sensitivity/`, `paired_check.csv` |
| How were mapped areas obtained? | `external/SOURCES.md`, `external/areas.csv` |
| How were the field panels constructed? | `lucas/README.md`, `lucas/PROTOCOL.md`, `lucas/splits.csv` |
| How does tail allocation affect detection? | `power/check_power.py`, `power/results.txt` |
| What resources did the implementation use? | `compute/` |

See [Reproduction and data access](docs/REPRODUCIBILITY.md) for inputs, limitations and additional analyses. Cite the version used with [CITATION.cff](CITATION.cff).
