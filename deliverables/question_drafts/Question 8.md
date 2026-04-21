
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

### Constraints Table — Approach 1: *DIR-EDG*

| ID  | **Parent**            | **Child**             |
| --- | --------------------- | --------------------- |
| 1   | season                | temperature           |
| 2   | season                | humidity              |
| 3   | season                | heating_activities    |
| 4   | season                | wind_speed            |
| 5   | season                | greenhouse_activities |
| 6   | season                | precipitation         |
| 7   | pm25_level            | aqi_category          |
| 8   | day_type              | pm25_level            |
| 9   | temperature           | heating_activities    |
| 10  | temperature           | greenhouse_activities |
| 11  | heating_activities    | pm25_level            |
| 12  | greenhouse_activities | pm25_level            |
| 13  | humidity              | pm25_level            |
| 14  | wind_direction        | pm25_level            |
| 15  | precipitation         | pm25_level            |
| 16  | wind_speed            | temperature           |
|     |                       |                       |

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

### Table Q8 — HC Scores With and Without Knowledge

| **Knowledge Approach**         | **BSF** | **SHD** | **F1** | **LL**    | **BIC**    | **Free Parameters** | **# Edges** | **Runtime (s)** |
| ------------------------------ | ------- | ------- | ------ | --------- | ---------- | ------------------- | ----------- | --------------- |
| Without knowledge              | 0.104   | 18.000  | 0.296  | -6573     | -6939.203  | 77                  | 10          | 8               |
| With knowledge: *DIR-EDG*      | 0.751   | 7.000   | 0.811  | -6327.326 | -11073.691 | 998                 | 20          | 16              |
| With knowledge: *[Approach 2]* | 0.803   | 5.000   | 0.857  | -6355.156 | -15039.386 | 1826                | 23          |                 |

---

### Written answer

I selected Directed Edges (DIR-EDG) and Initial Graph (INI-GRA) for three reasons. First, Constantinou, Guo and Kitson (2023) demonstrate these are among the most effective knowledge approaches for HC across a range of network sizes and sample sizes. Second, the two approaches represent opposite ends of the constraint spectrum — DIR-EDG enforces hard constraints that cannot be overridden, while INI-GRA provides a soft warm start that HC can freely modify — making a direct comparison informative. Third, my domain knowledge from Task 3 is well-suited to both: certain edges such as `season → temperature` and `pm25_level → aqi_category` are causally unambiguous and appropriate as hard directed constraints, while the full knowledge DAG provides a meaningful initial graph from which HC can explore the search space more efficiently than from an empty graph.

Both approaches produced substantial improvements in structural quality metrics. Without knowledge, HC converged to a poor local optimum: BSF 0.104, SHD 18.0, F1 0.296 with only 10 edges. DIR-EDG improved this to BSF 0.751, SHD 7.0, F1 0.811 (20 edges), and INI-GRA further to BSF 0.803, SHD 5.0, F1 0.857 (23 edges). These results were expected — domain knowledge constrains the search space and prevents the algorithm from settling on structurally incorrect solutions.

However, BIC worsened significantly: from −6,939 (no knowledge) to −11,073 (DIR-EDG) to −15,039 (INI-GRA). This is explained by the explosion in free parameters: 77 → 998 → 1,826. More edges produce larger CPTs, and BIC penalises model complexity relative to sample size. With only 730 samples, the dataset cannot adequately support the richer models produced under knowledge constraints, so BIC and structural metrics tell opposite stories.

Comparing the two approaches: DIR-EDG applies hard constraints — specified edges are guaranteed in the final graph. INI-GRA applies soft constraints — HC starts from the knowledge graph but can modify it freely. This explains the spurious `precipitation → season` reversal in the INI-GRA result: the algorithm overrode the initial direction because it locally improved BIC. Despite this, INI-GRA achieved slightly better structural scores than DIR-EDG, suggesting the warm start enabled broader exploration of the DAG space beyond the constrained edges.

**References:**
- Constantinou, A., Guo, Z., & Kitson, N. (2023). The impact of prior knowledge on causal structure learning. *Knowledge and Information Systems*, 65, 3385–3434. https://link.springer.com/article/10.1007/s10115-023-01858-x

