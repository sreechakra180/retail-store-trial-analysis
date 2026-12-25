# Chips Sales and Store Trial

Checks whether a new store layout really sold more chips.

<!-- demo:start -->
[![Watch the demo of Chips Sales and Store Trial](./demo-thumbnail.jpg)](https://drive.google.com/file/d/1aD7NdYFNlGESgyTL0fV36x_99DJPPZbA/view)

**[Watch the video on Google Drive](https://drive.google.com/file/d/1aD7NdYFNlGESgyTL0fV36x_99DJPPZbA/view)** (3:14, AI voice) · [Architecture](./ARCHITECTURE.md) · [Narration script](./DEMO_SCRIPT.md)

**Status:** Completed - comparison rerun
<!-- demo:end -->

## The problem

A shop tests a new layout in three stores. Sales go up, but would they have gone up anyway?

## What it does

- 264,834 purchase records
- Control store for each trial store
- Before and after comparison
- Final presentation

## How it works

```mermaid
flowchart LR
    n00["Transactions<br/>QVI_data.csv"]
    n10["Monthly sales<br/>Each store"]
    n20["Control store<br/>Most similar before the trial"]
    n30["Comparison<br/>February to April 2019"]
    n40["Report<br/>Slides and PDF"]
    n00 --> n10
    n10 --> n20
    n20 --> n30
    n30 --> n40
```

## Components

| Part | Where | What it does |
|---|---|---|
| Trial notebook | `Quantium_Store_Trial_Analysis_pdf (1).ipynb` | Original analysis |
| Rerun | `reproduce.py` | Main comparison |

## Design decisions

- Control stores separate the layout effect from the season

## Run it

```
pip install pandas matplotlib
python reproduce.py
```

## Built with

Python, pandas, SciPy, Matplotlib, PowerPoint

## Known limits

- Virtual job simulation, not employment at the company
- reproduce.py uses a simpler method than the notebook, so control stores differ
- No significance test in reproduce.py; the notebook has one

## Not in this repository

- The Quantium course files and model answers, which are not mine to share
- `QVI_data.csv`: the data file from the Quantium virtual job simulation
