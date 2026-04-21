
> *Compare the BIC score, the Log-Likelihood (LL) score, and the number of free parameters generated in Task 3, against the same values produced by the five structure learning algorithms you used in Task 4, and enter these values into Table Q7. What do you understand from the difference between those three scores? Are these the results you expected? Explain why.*

**[Maximum number of words: 200]**
**[Marks: 15]**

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

---

### Written answer

Three metrics capture different aspects of model quality. **Log-Likelihood (LL)** measures how well the learned graph fits the training data — higher (less negative) is better. **Free parameters** measure model complexity — more edges produce more CPT entries. **BIC** balances both by penalising complexity: BIC = LL − (k/2)·log(n), where k is free parameters and n is sample size.

HC, TABU, and GES achieve the best LL (−6573) and BIC (−6939.203) with 77 free parameters. Their superior LL more than compensates for the added complexity penalty, giving them the best overall BIC. The knowledge-based DAG and SaiyanH produce identical scores (BIC: −6993.493, LL: −6651.069, free params: 72) — SaiyanH converged to exactly the same structure as the manually constructed DAG. MAHC performs worst on all three metrics despite having 73 free parameters, meaning it added complexity without a proportional improvement in data fit.

These results are partially expected. The knowledge-based DAG fitting the data less well than pure data-driven algorithms is expected — it encodes domain knowledge rather than optimising for data fit. SaiyanH recovering the same structure as the knowledge DAG is a notable coincidence, suggesting the knowledge graph represents a locally optimal solution that SaiyanH's search also found. HC, TABU, and GES converging to the same solution reflects the limited structural variation the dataset supports.
