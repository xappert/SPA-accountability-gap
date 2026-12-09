# Data

## What is committed

- `decisions_index.csv`: one row per CRT decision in the corpus (neutral citation, CanLII URL, decision date). No decision text.
- `coded_decisions.csv`: the coded variables defined in `codebook/`.
- `bylaw_deviations.csv`: coded deviations from the Standard Bylaws (H4), identified by strata plan number only.

## What is not committed

- `raw/`: decision text, downloaded pages, and any land-title (LTSA) documents. These are excluded by `.gitignore`. The publishers' terms of use govern redistribution, so this repository links to sources instead of copying them.
- Anything relating to the author's own strata, or to any strata in litigation with the author.
