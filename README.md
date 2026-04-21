# Data Analytics Coursework 2 — Causal Analysis of Air Pollution in Tashkent

Coursework for **ECS784P (Data Analytics)** at Queen Mary University of London.

This project investigates the **causal relationships behind air pollution in Tashkent, Uzbekistan**, using Bayesian network structure learning. Local air-quality readings and meteorological data are combined with domain knowledge from environmental experts and the Uzbek National Committee of Ecology to build and learn causal DAGs via Bayesys, then validated as a Bayesian network in GeNIe.

## Project Navigation

### Specification & Manuals
- [specs/Coursework_2_Spec.md](specs/Coursework_2_Spec.md) — coursework brief
- [specs/bayesys_manual.md](specs/bayesys_manual.md) — Bayesys v3.671 user manual
- [raw/](raw/) — original PDFs, expert review, and Ecology Committee sources

### Research
- [research/dataset/](research/dataset/) — Tashkent air-quality + Open-Meteo weather data
  - [preprocess.py](research/dataset/preprocess.py) — discretisation & missing-value handling
  - [visualisations.ipynb](research/dataset/visualisations.ipynb) — exploratory plots
- [research/variables/shortlist_variables.md](research/variables/shortlist_variables.md) — final variable set
- [research/variables/categorization_rules.md](research/variables/categorization_rules.md) — discretisation rules
- [research/sources/](research/sources/) — expert review & Ecology Committee notes

### Deliverables
- [deliverables/Report.md](deliverables/Report.md) — full written report
- [deliverables/ECS784P_250805420_Report.pdf](deliverables/ECS784P_250805420_Report.pdf) — submitted PDF
- [deliverables/question_drafts/](deliverables/question_drafts/) — Q1–Q9 drafts
- [deliverables/artifacts/](deliverables/artifacts/) — Bayesys inputs/outputs
  - `dag/` — knowledge DAG (`DAGtrue.csv`)
  - `runs/` — HC, TABU, SaiyanH, MAHC, GES outputs
  - `runs_with_knowledge/` — Q8 knowledge-augmented runs
  - `bn/` — GeNIe Bayesian network (`GeNIe_BN.xdsl`)
- [deliverables/images/](deliverables/images/) — figures used in the report

## Coursework Questions (100 marks)

| Q | Topic | Marks |
|---|-------|-------|
| Q1 | Dataset description & suitability | 10 |
| Q2 | Knowledge-based DAG + justification | 10 |
| Q3 | Score table across 5 algorithms | 10 |
| Q4 | HC CPDAG — 3 causal classes | 10 |
| Q5 | Algorithm ranking vs manual | 10 |
| Q6 | Runtime comparison | 10 |
| Q7 | BIC / LL / free-params comparison | 15 |
| Q8 | Knowledge approaches applied to HC | 15 |
| Q9 | GeNIe BN — accuracy, confusion matrix, ROC | 10 |

## Tools

- **Bayesys** (Java / NetBeans) — structure learning
- **GeNIe** (BayesFusion, free academic) — Bayesian network inference & K-fold validation
- **Python** — dataset preparation
