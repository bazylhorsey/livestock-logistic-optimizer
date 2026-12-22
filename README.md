# Shorter Trips for Turkeys

[![Notebook](https://github.com/bazylhorsey/livestock-logistic-optimizer/actions/workflows/notebook.yml/badge.svg)](https://github.com/bazylhorsey/livestock-logistic-optimizer/actions/workflows/notebook.yml)

One of the largest turkey producers in the US trucks about 9 million young birds a year from 10 **brooder** farms to 66 **finisher** farms. This project works out which brooder should supply each finisher so the trucks drive as little as possible.

It's the code and data behind [Implementing concepts from green logistics in the turkey production supply chain](https://doi.org/10.3389/frsus.2024.1416964) (*Frontiers in Sustainability*, 2024).

![Yearly driving distance. Company records: 371,825 km in 2020 and 309,978 km in 2021. Recommended plan: 152,031 km.](images/annual_distance.png)

| Per year | Company records (2020–21 average) | Recommended plan | Change |
|---|---|---|---|
| Distance driven | 340,902 km | 152,031 km | **−55%** |
| Truck emissions | 365 t CO₂e | 163 t CO₂e | **−55%** |
| Birds lost in transport | 18,621 | 11,509 | **−38%** |

**[Read the notebook](brooder_allocation.ipynb)** for the full story, including why these totals are lower than the paper's.

## How it works

Birds spend five weeks at a brooder and 15 weeks at a finisher. A finisher takes twice as long to turn around, so each brooder needs two groups of finishers that take turns.

![A brooder sends flocks to group A and group B in turn. Each group is empty and clean again just as its next flock arrives.](images/rotation.png)

A mixed-integer program built with [Gurobi](https://www.gurobi.com) picks the groups. Every finisher gets one brooder, which limits how far disease can spread, and every group has room for a full flock.

## Run it

```
git clone https://github.com/bazylhorsey/livestock-logistic-optimizer
cd livestock-logistic-optimizer
pip install -r requirements.txt
jupyter notebook brooder_allocation.ipynb
```

You don't need a paid Gurobi license. `gurobipy` comes with a free one for non-production use that covers models of this size. If you see "License expired", upgrade `gurobipy`.

## What's here

| File | What it is |
|---|---|
| `brooder_allocation.ipynb` | The model, the plan and the results |
| `figures.py` | The charts |
| `data/large/brooder.csv`, `finisher.csv`, `distance.csv` | Farm sizes, truckloads and one-way distances in km |
| `data/large/published_plan.csv` | The assignments published in the paper |
| `data/large/company_trips.csv` | Yearly trips and birds lost by distance, averaged over 2020 and 2021 (Table 4 of the paper) |
| `data/test` | A smaller sample from the first version, with 4 brooders and 29 finishers |

## Cite it

> Wilson G, Horsey B, Stone R (2024). Implementing concepts from green logistics in the turkey production supply chain. *Frontiers in Sustainability* 5:1416964. https://doi.org/10.3389/frsus.2024.1416964

## License

The code is under the [MIT License](LICENSE). The data in `data/` comes from the company in the study and isn't covered by it.
