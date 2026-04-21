
> *Refer to your elapsed structure learning runtimes and compare them to the runtimes shown in Table 3.1 in the Bayesys manual. Indicate whether your results are consistent or not with the results shown in Table 3.1. Explain why.*

**[Maximum number of words: 100]**
**[Marks: 10]**

---
### Runtime Comparison Table

| **Algorithm** | **My Runtime (s)** | Average RT (Manual) | **Sports Avg RT (Manual)** | **Consistent?** |
| ------------- | ------------------ | ------------------- | -------------------------- | --------------- |
| HC            | 8                  | 7.1                 | 0                          | Yes/No          |
| TABU          | 7                  | 10.1                | 0                          | Yes/No          |
| GES           | 7                  | 52.8                | 0                          | No/No           |
| SaiyanH       | 8                  | 116.0               | 0.5                        | No/No           |
| MAHC          | 8                  | 123.6               | 0.5                        | No/No           |

---

### Written answer

Results are mixed depending on the reference used. Against the Sports network (similar size), my runtimes (7–8s) are higher than the near-zero Sports averages, likely due to hardware differences and more discrete states per variable increasing CPT computation. Against the overall manual averages, HC (8s vs 7.1s) and TABU (7s vs 10.1s) are broadly consistent. However, GES (7s vs 52.8s), SaiyanH (8s vs 116.0s), and MAHC (8s vs 123.6s) are far below their manual averages — because those averages include much larger networks where these algorithms scale poorly. On a small 10-node dataset, their runtimes remain low.
