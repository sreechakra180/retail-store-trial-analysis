# Architecture: Chips Sales and Store Trial

## Overview

A shop tests a new layout in three stores. Sales go up, but would they have gone up anyway? Checks whether a new store layout really sold more chips.

## Diagram

```mermaid
flowchart LR
  n0["Transactions<br/><small>QVI_data.csv</small>"]
  n1["Monthly sales<br/><small>Each store</small>"]
  n2["Control store<br/><small>Most similar before the trial</small>"]
  n3["Comparison<br/><small>February to April 2019</small>"]
  n4["Report<br/><small>Slides and PDF</small>"]
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
```

## Components

| Component | Location | Responsibility |
|---|---|---|
| Trial notebook | `Quantium_Store_Trial_Analysis_pdf (1).ipynb` | Original analysis |
| Data | `QVI_data.csv` | Purchases |
| Rerun | `reproduce.py` | Main comparison |
| Slides | `Task 3 - presentation BY SREE CHAKRA REDDY.pptx` | Final presentation |

## Data flow

1. Add up sales for each store and month
2. Find the most similar store before the trial
3. Scale the control store
4. Compare sales during the trial

## Key design decisions

- Control stores separate the layout effect from the season

## Limitations and current status

**Status:** Completed - comparison rerun

- Virtual job simulation, not employment at the company
- reproduce.py uses a simpler method than the notebook, so control stores differ
- No significance test in reproduce.py; the notebook has one
- In the notebook, store 77 is compared with store 119, which is four times larger, and store 88 with store 14, which is 33 times smaller. The difference existed before the trial
- With matching control stores, the sales increase is not statistically certain (p = 0.27, 0.20 and 0.08)
