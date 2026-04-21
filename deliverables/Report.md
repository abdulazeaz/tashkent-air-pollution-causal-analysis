# ECS784P Data Analytics — Coursework 2

_Queen Mary University of London_

| **Student ID** | 250805420                 |
| -------------- | ------------------------- |
| **Name**       | Abdulaziz Mirzaev         |
| **Email**      | a.mirzaev@se25.qmul.ac.uk |
| **Module**     | ECS784P — Data Analytics  |

---

## Table of Contents

1. [[#Question 1]]
2. [[#Question 2]]
3. [[#Question 3]]
4. [[#Question 4]]
5. [[#Question 5]]
6. [[#Question 6]]
7. [[#Question 7]]
8. [[#Question 8]]
9. [[#Question 9]]
10. [[#Limitations and Future Work]]
11. [[#References]]
12. [[#Appendices]]

---

## Question 1

> *Discuss the research area and the data set you have prepared, along with pointers to your data sources. Screen-capture part of the final version of your data set and present it here as a Figure. Explain why you considered this data set to be suitable for structure learning, and what questions you expect a structure learning algorithm to answer.*

**[Maximum number of words: 150] [Marks: 10]**

---

Uzbekistan ranked among the top 10 most polluted countries in 2025 (IQAir), with Tashkent recording PM2.5 concentrations 3.4× above WHO guidelines in November 2025. The causes remain actively disputed — spanning seasonal temperature inversions, desert dust, greenhouse belt emissions, and traffic — making this a compelling subject for causal structure learning.

The dataset combines air quality measurements from the Tashkent Open Data Centre (opendata.tashkent.uz, 10 monitoring stations) and meteorological data from Open-Meteo (open-meteo.com). After aggregating to daily averages and discretizing all continuous variables, the final dataset covers January 2024–December 2025: **730 rows × 11 categorical variables**, with no missing values.

Variables span distinct causal layers — from meteorological conditions and anthropogenic activity through to pollution outcomes — making directional dependency discovery meaningful and interpretable, rather than a purely correlational analysis.

**Expected research questions:**
- Which factors causally drive PM2.5 levels in Tashkent?
- Is seasonal heating and greenhouse activity a stronger causal driver than meteorological dispersion factors?
- What is the dominant causal pathway to unhealthy AQI levels?

---

**Figure 1.** Tashkent ranked as the most polluted city globally on November 20, 2025.

![IQAir city ranking — Tashkent Nov 2025|centre|697](images/iqair_ranking_nov2025.png)

**Figure 2.** Air quality map of Tashkent, Uzbekistan, November 20, 2025. Source: IQAir.

![IQAir air quality map — Tashkent Nov 2025](images/iqair_map_nov2025.png)

**Figure 3.** Sample of the final `trainingData.csv` (first 10 rows).

![Dataset screenshot|697](images/dataset_screenshot.png)

**Figure 4.** Tashkent Covered in Smoke

![PM2.5 monthly trend|554](images/gazeta_image_pollution.png)

---

## Question 2

> *Present your knowledge-based DAG (i.e., DAGtrue.pdf or the corresponding DAGtrue.csv graph visualised through the web editor), and briefly describe the information you have considered to produce this graph. For example, did you refer to the literature to obtain the necessary knowledge, or did you consider your own knowledge to be sufficient for this problem? If you referred to the literature to obtain additional information, provide references and very briefly describe the knowledge gained from each paper. If you did not refer to the literature, justify why you considered your own knowledge to be sufficient in determining the knowledge-based graph.*

**[Maximum number of words: 200] [Marks: 10]**

---

**Figure Q2.** Knowledge-based DAG (DAGtrue).

![Knowledge-based DAG](images/graph-3.svg)

`Season` is the root node of the graph, driving both meteorological and anthropogenic variables. Uzbekistan's continental climate produces extreme seasonal contrasts — scorching summers and harsh winters — which directly determine heating demand, greenhouse operation, wind behaviour, humidity, and precipitation patterns.

The two anthropogenic nodes — `heating_activity` and `greenhouse_activity` — are caused by both season and temperature. This reflects the documented reality: the National Committee of Ecology of Uzbekistan reports heating (homes, industry, greenhouses) accounts for **28% of PM2.5** emissions in Tashkent. Tashkent is encircled by two rings of greenhouses — 1,875 within a 5km radius alone — most of which burn coal or mazut without filters during the October–March season.

![[Gemini_Generated_Image_ma9za5ma9za5ma9z.png|630]]
_Source: Gazeta.uz_

![[Data Analytics/Coursework-2/deliverables/images/64bl30alemdadmSFfeo17639674546853_b.webp]]
_Source: Gazeta.uz_

`humidity` and `precipitation` causally suppress PM2.5: meteorologist Bakhtiyor Kadirov (NIGMI, Gazeta.uz, Nov 2025) states that dry soil lifts easily into air, while wet soil binds particles. 2025 was Tashkent's driest year since 1917, eliminating natural atmospheric washing. `wind_speed` and `wind_direction` are driven by season — average wind speed declined from 1.7 m/s (1980s) to 1.3 m/s recently, worsening winter inversions. W/SW winds bring desert dust and greenhouse smoke from across the Kazakh border.

Finally, `pm25_level` directly determines `aqi_category` per the US EPA standard.

Personal knowledge as a Tashkent native, validated by two primary sources — NIGMI expert Kadirov and the official National Committee of Ecology — was considered sufficient. No additional academic literature was required.

## Question 3

> *Complete Table Q3 below with the results you have obtained by applying each of the algorithms to your data set during Task 4. Compare your CPDAG scores produced by F1, SHD and BSF with the corresponding CPDAG scores shown in Table 3.1 (page 13) in the Bayesys manual. Specifically, are your scores mostly lower, similar, or higher compared to those shown in Table 3.1 in the manual? Why do you think this is? Is this the result you expected? Explain why.*

**\[Maximum number of words: 250\]**
**\[Marks: 10\]**

---
### Table Q3 — Algorithm Results

| **Algorithm** | **CPDAG (BSF)** | **CPDAG (SHD)** | **CPDAG (F1)** | **LL score** | **BIC score** | **# free params** | **Runtime (s)** |
| ------------- | --------------- | --------------- | -------------- | ------------ | ------------- | ----------------- | --------------- |
| **HC**        | 0.104           | 18.000          | 0.296          | -6573        | -6939.203     | 77                | 8               |
| **TABU**      | 0.104           | 18.000          | 0.296          | -6573        | -6939.203     | 77                | 7               |
| **SaiyanH**   | 0.074           | 18.500          | 0.259          | -6651.069    | -6993.493     | 72                | 8               |
| **MAHC**      | 0.074           | 18.500          | 0.269          | -6819.021    | -7166.200     | 73                | 8               |
| **GES**       | 0.104           | 18.000          | 0.296          | -6573        | -6939.203     | 77                | 7               |

---
More in detail comparison - Appendix A.

Across all five algorithms, my CPDAG scores are consistently and substantially lower than the Sports network averages from Table 3.1. BSF scores range from 0.074 to 0.104, compared to Sports averages of 0.364–0.567. F1 scores (0.259–0.296) fall well below Sports averages (0.503–0.686). SHD scores (18.0–18.5) are significantly higher — indicating more structural errors — than Sports averages (6.5–9.75). BIC is the only metric where my results appear better, but this is misleading: BIC values are less negative purely because my dataset has 730 samples, whereas Sports results at $10^3$ samples already yield BIC around −16,000. The smaller sample produces a smaller absolute BIC, not a better-fit model. 

The poor structural recovery has two main causes. First, my dataset relies heavily on proxy variables: `heating_activity` and `greenhouse_activity` are both deterministically derived from `season` and `temperature`, creating near-perfect statistical co-dependencies. Structure learning algorithms cannot distinguish these constructed correlations from genuine causal edges, and tend to recover spurious or reversed edges rather than the true DAG skeleton. Second, with only 730 samples and 10 nodes, the data is relatively sparse relative to the model complexity, limiting the statistical power needed to identify v-structures and orient edges correctly.

This result was largely expected. Real-world datasets with proxy variables and limited sample sizes are known to be harder for structure learning than the clean, purpose-built benchmark networks used in the Bayesys manual. The Sports network, learned from simulated data with known ground truth, represents a more favourable scenario than causal discovery on observational environmental data.

---
## Question 4

> *Present the CPDAG generated by HC (i.e., CPDAGlearned.pdf or the corresponding CPDAGlearned.csv graph visualised through the web editor). Highlight the three causal classes in the CPDAG. You only need to highlight one example for each causal class. If a causal class is not present in the CPDAG, explain why this might be the case.*

**[Maximum number of words: 200] [Marks: 10]**

---

**Figure Q4.** CPDAG learned by HC.

![[Data Analytics/Coursework-2/deliverables/artifacts/runs/HC/CPDAGlearned.svg]]

The HC algorithm produced the CPDAG shown above. All ten edges are undirected, meaning the algorithm identified no v-structures and could not compel any edge orientation. Every edge belongs to the same Markov equivalence class and is reversible.

Despite the lack of directed edges, the three causal connection types can still be identified structurally from the learned skeleton:

**Chain** — `season — temperature — heating_activity` represents a serial connection, where `temperature` mediates the influence of `season` on `heating_activity`. Information flows along this path and is blocked when `temperature` is observed.

**Common Cause (Fork)** — `wind_direction — humidity — precipitation` shows `humidity` acting as a common cause of both `wind_direction` and `precipitation`. Conditioning on `humidity` blocks the spurious association between the two downstream variables.

**Common Effect (Collider)** — This class is absent from the CPDAG. A collider requires two unconnected nodes sharing a common child, producing a v-structure. In this dataset, every node with multiple parents has those parents directly connected (e.g. `heating_activity` has parents `season` and `temperature`, which are themselves linked), so no valid v-structure exists. Consequently, no edges are compelled and the CPDAG contains only undirected edges.

---
## Question 5

> *Rank the six algorithms by score, as determined by each of the three metrics specified in Table Q5. Are your rankings consistent with the rankings shown under the column "Rankings according to the Bayesys manual" in Table Q5 below? Is this the result you expected? Explain why.*

**[Maximum number of words: 200] [Marks: 10]**

---

### Table Q5 — Algorithm Rankings

| **Rank** | **Your Rankings — BSF** | **Your Rankings — SHD** | **Your Rankings — F1** | **Manual Rankings — BSF** | **Manual Rankings — SHD** | **Manual Rankings — F1** |
| -------- | ----------------------- | ----------------------- | ---------------------- | ------------------------- | ------------------------- | ------------------------ |
| 1        | HC [0.104]              | SaiyanH [18.500]        | HC [0.296]             | SaiyanH [0.516]           | MAHC [44.6]               | SaiyanH [0.584]          |
| 2        | TABU [0.104]            | MAHC [18.500]           | TABU [0.296]           | TABU [0.515]              | TABU [49.21]              | TABU [0.569]             |
| 3        | GES [0.104]             | HC [18.000]             | GES [0.296]            | HC [0.514]                | HC [49.46]                | HC [0.567]               |
| 4        | SaiyanH [0.074]         | TABU [18.000]           | MAHC [0.269]           | GES [0.505]               | GES [50.56]               | MAHC [0.562]             |
| 5        | MAHC [0.074]            | GES [18.000]            | SaiyanH [0.259]        | MAHC [0.487]              | SaiyanH [55.22]           | GES [0.557]              |

---

My rankings are largely inconsistent with the Bayesys manual. In the manual, SaiyanH ranks first for both BSF and F1, while MAHC leads on SHD. In my results, HC, TABU, and GES share the top position across all three metrics, while SaiyanH performs among the worst for BSF and F1 — the opposite of the manual's findings.

The most striking reversal concerns SaiyanH: it ranks last in the manual for SHD (55.22) yet produces the joint-best SHD in my results (18.5 alongside MAHC). Conversely, MAHC — the manual's SHD leader — ties for the worst SHD in my dataset.

This inconsistency was not fully expected, but it is explainable. Two factors dominate. First, my scores show near-complete ties: HC, TABU, and GES produce identical BSF, SHD, and F1 values, meaning the ranking differences are statistically meaningless — the algorithms converge on the same poor local solution rather than exhibiting genuinely different search behaviour. Second, the proxy variables (`heating_activity`, `greenhouse_activity`) create a near-deterministic dependency chain that collapses the effective search space, removing the structural complexity that distinguishes algorithm performance in the manual's benchmark networks. With a simpler, more degenerate graph topology, the algorithmic differences that drive the manual's rankings simply do not manifest.

---

## Question 6

> *Refer to your elapsed structure learning runtimes and compare them to the runtimes shown in Table 3.1 in the Bayesys manual. Indicate whether your results are consistent or not with the results shown in Table 3.1. Explain why.*

**[Maximum number of words: 100] [Marks: 10]**

---

| **Algorithm** | **My Runtime (s)** | **Average RT (Manual)** | **Sports Avg RT (Manual)** | **Consistent?** |
| ------------- | ------------------ | ----------------------- | -------------------------- | --------------- |
| HC            | 8                  | 7.1                     | 0                          | Yes/No          |
| TABU          | 7                  | 10.1                    | 0                          | Yes/No          |
| GES           | 7                  | 52.8                    | 0                          | No/No           |
| SaiyanH       | 8                  | 116.0                   | 0.5                        | No/No           |
| MAHC          | 8                  | 123.6                   | 0.5                        | No/No           |

Results are mixed depending on the reference used. Against the Sports network (similar size), my runtimes (7–8s) are higher than the near-zero Sports averages, likely due to hardware differences and more discrete states per variable increasing CPT computation. Against the overall manual averages, HC (8s vs 7.1s) and TABU (7s vs 10.1s) are broadly consistent. However, GES (7s vs 52.8s), SaiyanH (8s vs 116.0s), and MAHC (8s vs 123.6s) are far below their manual averages — because those averages include much larger networks where these algorithms scale poorly. On a small 10-node dataset, their runtimes remain low.

---

## Question 7

> *Compare the BIC score, the Log-Likelihood (LL) score, and the number of free parameters generated in Task 3, against the same values produced by the five structure learning algorithms you used in Task 4, and enter these values into Table Q7. What do you understand from the difference between those three scores? Are these the results you expected? Explain why.*

**[Maximum number of words: 200] [Marks: 15]**

---

### Table Q7 — BIC, LL, and Free Parameters

| **Algorithm**                    | **BIC**   | **Log-Likelihood** | **Free Parameters** |
| -------------------------------- | --------- | ------------------ | ------------------- |
| **Knowledge-based DAG (Task 3)** | -6993.493 | -6651.069          | 72                  |
| **HC**                           | -6939.203 | -6573              | 77                  |
| **TABU**                         | -6939.203 | -6573              | 77                  |
| **SaiyanH**                      | -6993.493 | -6651.069          | 72                  |
| **MAHC**                         | -7166.200 | -6819.021          | 73                  |
| **GES**                          | -6939.203 | -6573              | 77                  |

Three metrics capture different aspects of model quality. **Log-Likelihood (LL)** measures how well the learned graph fits the training data — higher (less negative) is better. **Free parameters** measure model complexity — more edges produce more CPT entries. **BIC** balances both by penalising complexity: BIC = LL − (k/2)·log(n), where k is free parameters and n is sample size.

HC, TABU, and GES achieve the best LL (−6573) and BIC (−6939.203) with 77 free parameters. Their superior LL more than compensates for the added complexity penalty, giving them the best overall BIC. The knowledge-based DAG and SaiyanH produce identical scores (BIC: −6993.493, LL: −6651.069, free params: 72) — SaiyanH converged to exactly the same structure as the manually constructed DAG. MAHC performs worst on all three metrics despite having 73 free parameters, meaning it added complexity without a proportional improvement in data fit.

These results are partially expected. The knowledge-based DAG fitting the data less well than pure data-driven algorithms is expected — it encodes domain knowledge rather than optimising for data fit. SaiyanH recovering the same structure as the knowledge DAG is a notable coincidence, suggesting the knowledge graph represents a locally optimal solution that SaiyanH's search also found. HC, TABU, and GES converging to the same solution reflects the limited structural variation the dataset supports.

---
## Question 8

 > *Select TWO knowledge approaches from those covered in Week 11 Lecture and Lab; i.e., any two of the following: a) Directed, b) Undirected, c) Forbidden, d) Temporal, e) Initial graph, f) Variables are relevant, and g) Target nodes. Apply each of the two approaches to the structure learning process of HC, separately (i.e. only use one knowledge approach at a time). It is up to you to decide how many constraints to specify for each approach. Then, complete Table Q8 and explain the differences in scores produced before and after incorporating knowledge. Are these the results you expected? Explain why.*
 > 
 > *Remember to clarify which two knowledge approaches you have selected from those listed between (a) and (g) above, and show in a separate/new table the constraints you have specified for each approach. These constraints must come from your knowledge graph you have produced in Task 3. Note that knowledge approach (f) does not require any constraints; but yes, you can still use this as one of your two selections.*

**[Maximum number of words: 300]**
**[Marks: 15]**

---

### Selected Knowledge Approaches

- **Approach 1:** *Directed Edges (DIR - EDG)*
- **Approach 2:** *Initial Graph (INI - GRA)*

---

### Table Q8 — HC Scores With and Without Knowledge

| **Knowledge Approach**    | **BSF** | **SHD** | **F1** | **LL**    | **BIC**    | **Free Parameters** | **# Edges** | **Runtime (s)** |
| ------------------------- | ------- | ------- | ------ | --------- | ---------- | ------------------- | ----------- | --------------- |
| Without knowledge         | 0.104   | 18.000  | 0.296  | -6573     | -6939.203  | 77                  | 10          | 8               |
| With knowledge: *DIR-EDG* | 0.751   | 7.000   | 0.811  | -6327.326 | -11073.691 | 998                 | 20          | 16              |
| With knowledge: *INI-GRA* | 0.803   | 5.000   | 0.857  | -6355.156 | -15039.386 | 1826                | 23          | 23              |

---

Constraint tables can be found in Appendix B.

---

I selected Directed Edges (DIR-EDG) and Initial Graph (INI-GRA) for three reasons. First, Constantinou, Guo and Kitson (2023) demonstrate these are among the most effective knowledge approaches for HC across a range of network and sample sizes. Second, the two approaches represent opposite ends of the constraint spectrum — DIR-EDG enforces hard constraints that cannot be overridden, while INI-GRA provides a soft warm start that HC can freely modify — making a direct comparison informative. Third, my domain knowledge from Task 3 is well-suited to both: certain edges such as `season → temperature` and `pm25_level → aqi_category` are causally unambiguous and appropriate as hard directed constraints, while the full knowledge DAG provides a meaningful initial graph. Constraint tables are provided in Appendix B.

Both approaches produced substantial improvements in structural quality metrics. Without knowledge, HC converged to a poor local optimum: BSF 0.104, SHD 18.0, F1 0.296 with only 10 edges. DIR-EDG improved this to BSF 0.751, SHD 7.0, F1 0.811 (20 edges), and INI-GRA further to BSF 0.803, SHD 5.0, F1 0.857 (23 edges). These results were expected — domain knowledge constrains the search space and prevents the algorithm from settling on structurally incorrect solutions.

However, BIC worsened significantly: from −6,939 (no knowledge) to −11,073 (DIR-EDG) to −15,039 (INI-GRA). This is explained by the explosion in free parameters: 77 → 998 → 1,826. More edges produce larger CPTs, and BIC penalises model complexity relative to sample size. With only 730 samples, the dataset cannot adequately support the richer models produced under knowledge constraints, so BIC and structural metrics tell opposite stories.

Comparing the two approaches: DIR-EDG applies hard constraints — specified edges are guaranteed in the final graph. INI-GRA applies soft constraints — HC starts from the knowledge graph but can modify it freely. This explains the spurious `precipitation → season` reversal in the INI-GRA result: the algorithm overrode the initial direction because it locally improved BIC. Despite this, INI-GRA achieved slightly better structural scores than DIR-EDG, suggesting the warm start enabled broader exploration of the DAG space beyond the constrained edges.

### Figure Q8.1 - DAGtrue Graph

![[Data Analytics/Coursework-2/deliverables/artifacts/dag/DAGtrue.svg]]

### Figure Q8.2 - DIR-EDG graph

![[Data Analytics/Coursework-2/deliverables/artifacts/runs_with_knowledge/DIR-EDG/DAGlearned.svg]]

### Figure Q8.3 - INI-GRA graph

![[Data Analytics/Coursework-2/deliverables/artifacts/runs_with_knowledge/INI-GRA/DAGlearned.svg]]



---

## Question 9

> *The tasks enumerated below refer to the subtasks under Task 5 described on pages 8-10.*
> 1. *Provide a screen capture of your network (see subtask 4).*
> 2. *Present and explain the results on Classification Accuracy (see subtask 6).*
> 3. *Present and explain the Confusion Matrix (see subtask 6).*
> 4. *Present and explain the ROC Curve (see subtask 6).*

**[Maximum number of words: 300] [Marks: 10]**

---

### 1. Network Screen Capture

**Figure Q9.1.** GeNIe Bayesian Network loaded from `GeNIe_BN.xdsl`.

![[question9_bn_nodes.png]]

---

### 2. Classification Accuracy

![[Classification_Accuracy.png]]

The overall accuracy across all four validated nodes is **74.66%** (2,180/2,920). `heating_activity` achieves perfect accuracy (100%), which is expected since it is a proxy variable deterministically derived from season and temperature — the model recovers it trivially. `season` (68.8%) and `pm25_level` (67.7%) show moderate accuracy. `aqi_category` achieves 62.2%, with `a_moderate` predicted well (81.2%) but minority classes (`a_unhealthy`, `a_good`, `a_very_unhealthy`) scoring 0% — the model collapses predictions toward the dominant class.

---

### 3. Confusion Matrix

![[aqi_category.png]]

![[pm25_level.png]]

For `aqi_category`, the model correctly classifies most `a_moderate` cases (372/458) but completely fails on `a_unhealthy` (0/42), `a_good` (0/77), and `a_very_unhealthy` (0/2). These are misclassified predominantly as `a_moderate` or `a_unhealthy_for_sensitive_groups`. This reflects class imbalance — moderate days dominate the dataset, biasing the model toward the majority class. Detailed confusion matrices are in Appendix C.

For `pm25_level`, the dominant range `a_12_35_5` is well-predicted (430/481), while extreme ranges `a_0_12` (0/28) and `a_150_5_250_5` (0/2) are entirely missed, again due to class imbalance and sparse representation of extreme pollution events.

---

### 4. ROC Curve

![[ROC_Curve_aqi_category.png]]

![[ROC_Curve_aqi_good.png]]

The ROC curves for `aqi_category` show AUC of **0.819** for `a_unhealthy_for_sensitive_groups` and **0.763** for `a_good`. Both exceed the 0.5 random baseline, indicating the model has genuine discriminative ability despite poor classification accuracy on minority classes. The higher AUC for `a_unhealthy_for_sensitive_groups` reflects that this class is more represented in training data than `a_good`, giving the model more signal to learn from.

## Limitations and Future Work

- **Sample size & class imbalance** — Only 730 samples; rare AQI classes (`a_good`, `a_very_unhealthy`) severely underrepresented. A broader date range or IQAir historical data would help.
- **Proxy variables** — `heating_activity` and `greenhouse_activity` are derived from season/temperature, not measured. Replace with fuel consumption records or satellite thermal data for genuine causal signal.
- **Transport** — `day_type` was ineffective as a traffic proxy. TomTom or Yandex Maps congestion data would provide a real `traffic_volume` variable.
- **Pollutant scope** — Only PM2.5 modelled. Adding $\text{NO}_2$, $\text{SO}_2$, $\text{O}_3$ would capture a broader picture of Tashkent's air quality.

## References

- Kadirov, B. (2025). Expert review on Tashkent air quality. *Gazeta.uz*, 24 Nov 2025. https://www.gazeta.uz/ru/2025/11/24/air-polution/
- National Committee of Ecology of Uzbekistan (2025). Analysis of air pollution causes in Tashkent. *Gazeta.uz*, 23 Nov 2025. https://www.gazeta.uz/ru/2025/11/23/air-pollution-tashkent/
- Constantinou, A., Guo, Z., & Kitson, N. (2023). The impact of prior knowledge on causal structure learning. *Knowledge and Information Systems*, 65, 3385–3434. https://link.springer.com/article/10.1007/s10115-023-01858-x

---
## Appendices
### Appendix A

### Comparison Tables — My Results vs Sports Network Average (Bayesys Manual)

> Reference: Sports network (9 nodes, 15 edges) — closest in size to this dataset (10 nodes, 16 edges, 730 samples)
> ↑ = better than reference &nbsp;|&nbsp; ↓ = worse than reference
> BSF, F1, BIC: higher is better &nbsp;|&nbsp; SHD, Runtime: lower is better

#### HC

| Metric | Your Score | Sports Avg | Diff | |
|--------|-----------|------------|------|-|
| BSF | 0.104 | 0.567 | −0.463 | ↓ |
| SHD | 18.000 | 6.500 | +11.500 | ↓ |
| F1 | 0.296 | 0.655 | −0.359 | ↓ |
| BIC | −6939.203 | −431881.7 | +424942.5 | ↑ |
| Runtime (s) | 8 | 0 | +8 | ↓ |

#### TABU

| Metric      | Your Score | Sports Avg | Diff      |     |
| ----------- | ---------- | ---------- | --------- | --- |
| BSF         | 0.104      | 0.547      | −0.443    | ↓   |
| SHD         | 18.000     | 6.880      | +11.120   | ↓   |
| F1          | 0.296      | 0.637      | −0.341    | ↓   |
| BIC         | −6939.203  | −431853.8  | +424914.6 | ↑   |
| Runtime (s) | 7          | 0          | +7        | ↓   |

#### SaiyanH

| Metric | Your Score | Sports Avg | Diff | |
|--------|-----------|------------|------|-|
| BSF | 0.074 | 0.569 | −0.495 | ↓ |
| SHD | 18.500 | 6.750 | +11.750 | ↓ |
| F1 | 0.259 | 0.686 | −0.427 | ↓ |
| BIC | −6993.493 | −432919.0 | +425925.5 | ↑ |
| Runtime (s) | 8 | 0.5 | +7.5 | ↓ |

#### MAHC

| Metric | Your Score | Sports Avg | Diff | |
|--------|-----------|------------|------|-|
| BSF | 0.074 | 0.364 | −0.290 | ↓ |
| SHD | 18.500 | 9.750 | +8.750 | ↓ |
| F1 | 0.269 | 0.503 | −0.234 | ↓ |
| BIC | −7166.200 | −435944.5 | +428778.3 | ↑ |
| Runtime (s) | 8 | 0.5 | +7.5 | ↓ |

#### GES

| Metric | Your Score | Sports Avg | Diff | |
|--------|-----------|------------|------|-|
| BSF | 0.104 | 0.567 | −0.463 | ↓ |
| SHD | 18.000 | 6.500 | +11.500 | ↓ |
| F1 | 0.296 | 0.655 | −0.359 | ↓ |
| BIC | −6939.203 | −431881.7 | +424942.5 | ↑ |
| Runtime (s) | 7 | 0 | +7 | ↓ |

---

### Appendix B — Knowledge Approach Constraints

### Constraints Table — Approach 1: *DIR-EDG*

| ID  | **Parent**            | **Child**             |
| --- | --------------------- | --------------------- |
| 1   | season                | temperature           |
| 2   | season                | humidity              |
| 3   | season                | heating_activity    |
| 4   | season                | wind_speed            |
| 5   | season                | greenhouse_activity |
| 6   | season                | precipitation         |
| 7   | pm25_level            | aqi_category          |
| 8   | day_type              | pm25_level            |
| 9   | temperature           | heating_activity    |
| 10  | temperature           | greenhouse_activity |
| 11  | heating_activity    | pm25_level            |
| 12  | greenhouse_activity | pm25_level            |
| 13  | humidity              | pm25_level            |
| 14  | wind_direction        | pm25_level            |
| 15  | precipitation         | pm25_level            |
| 16  | wind_speed            | temperature           |

---

### Constraints Table — Approach 2: *INI-GRA*

| **ID** | **Parent**          | **Child**           |
| ------ | ------------------- | ------------------- |
| 1      | season              | temperature         |
| 2      | season              | heating_activity    |
| 3      | season              | greenhouse_activity |
| 4      | season              | precipitation       |
| 5      | season              | humidity            |
| 6      | season              | wind_speed          |
| 7      | season              | wind_direction      |
| 8      | temperature         | heating_activity    |
| 9      | temperature         | greenhouse_activity |
| 10     | humidity            | pm25_level          |
| 11     | wind_speed          | pm25_level          |
| 12     | wind_direction      | pm25_level          |
| 13     | precipitation       | pm25_level          |
| 14     | heating_activity    | pm25_level          |
| 15     | greenhouse_activity | pm25_level          |
| 16     | pm25_level          | aqi_category        |
| 17     | day_type            | pm25_level          |

---

### Appendix C

![[aqi_category.png]]

![[heating_activity.png]]

![[pm25_level.png]]

![[season.png]]
