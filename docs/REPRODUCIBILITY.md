# Reproduction and data access

Version 1.0.0 accompanies manuscript revision V59.1. The ZIP preserves the relative paths used by the analysis scripts.

## Verification

Run `python verify.py` from the repository root. A successful run ends with `All checks passed.` The verifier checks the archive and its 99 listed files. It tests stored results and recomputes S19 from counts. It does not rerun all simulations, time the algorithms or download the original field surveys.

For manual inspection, extract the archive to an empty working directory. Follow its README for the individual commands. Use a separate copy for regeneration because some scripts replace output files. Plotting also requires Matplotlib.

## Data sources

The matched field analysis uses [Eurostat LUCAS 2015](https://ec.europa.eu/eurostat/en/web/lucas/database/2015) and [Eurostat LUCAS 2018](https://ec.europa.eu/eurostat/en/web/lucas/database/2018). The archive contains derived counts and reconstruction instructions. Obtain raw microdata from Eurostat under the applicable terms. See `lucas/check.txt` for source checksums. The analysis and interpretations are the authors' own.

The nine map overlays use published totals documented in `external/SOURCES.md`. Simulated samples drawn from those totals are distinct from the matched field observations.

## Interpretation

The first field split uses separate records for the margins, audit and reference. Additional partitions reuse sites. Their country-level results are dependent. The comparisons of tail allocation are exploratory. Historical biological score vectors, raw atlas data and checkpoints are outside the scope of this release.
