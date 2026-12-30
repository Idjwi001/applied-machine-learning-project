# Grouping US Banks by Type

A small machine learning project by **Crispin Busane**.

**Question:** can we sort US banks into a few simple types, using their size, loans, investments, own money, profit and running costs?

**Method:** unsupervised learning (clustering).

**Data:** [Institution Financial and Regulatory Data](https://catalog.data.gov/dataset/institution-financial-and-regulatory-data) from the FDIC. It covers 4,214 banks on 30 September 2026. The file `fdic_banks_2026Q3.csv` is the original download.

## Files
| File | What it is |
|---|---|
| `modeling.ipynb` | The analysis |
| `fdic_banks_2026Q3.csv` | The data |
| `module_summary.pdf` | The final report |
| `report.md` | Text of the report |
| `make_report.py` | Turns `report.md` into the PDF |
| `requirements.txt` | Package versions |
| `figures/` | Charts made by the notebook |

## Main result
K-means found three groups:

| Group | Banks | In short |
|---|---|---|
| Steady lenders | 2,347 | Lend a lot, good profit |
| Investment-focused | 1,056 | Lend less, hold more investments |
| High-cost lenders | 799 | High running costs, low profit |

The silhouette score is 0.247, so the groups overlap.

![Group profiles](figures/group_profiles.png)

## How to run it
```
pip install -r requirements.txt
jupyter notebook modeling.ipynb
python make_report.py
```
