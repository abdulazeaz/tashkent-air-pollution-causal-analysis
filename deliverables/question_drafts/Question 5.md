
> *Rank the six algorithms by score, as determined by each of the three metrics specified in Table Q5. Are your rankings consistent with the rankings shown under the column "Rankings according to the Bayesys manual" in Table Q5 below? Is this the result you expected? Explain why.*

**[Maximum number of words: 200]**
**[Marks: 10]**

---

### Table Q5 — Algorithm Rankings

| **Rank** | **Your Rankings — BSF** | **Your Rankings — SHD** | **Your Rankings — F1** | **Manual Rankings — BSF** | **Manual Rankings — SHD** | **Manual Rankings — F1** |
| -------- | ----------------------- | ----------------------- | ---------------------- | ------------------------- | ------------------------- | ------------------------ |
| 1        | HC \[0.104\]            | SaiyanH [18.500]        | HC [0.296]             | SaiyanH [0.516]           | MAHC [44.6]               | SaiyanH [0.584]          |
| 2        | TABU [0.104]            | MAHC [18.500]           | TABU [0.296]           | TABU [0.515]              | TABU [49.21]              | TABU [0.569]             |
| 3        | GES [0.104]             | HC [18.000]             | GES [0.296]            | HC [0.514]                | HC [49.46]                | HC [0.567]               |
| 4        | SaiyanH [0.074]         | TABU [18.000]           | MAHC [0.269]           | GES [0.505]               | GES [50.56]               | MAHC [0.562]             |
| 5        | MAHC [0.074]            | GES [18.000]            | SaiyanH [0.259]        | MAHC [0.487]              | SaiyanH [55.22]           | GES [0.557]              |

---

### Written answer

My rankings are largely inconsistent with the Bayesys manual. In the manual, SaiyanH ranks first for both BSF and F1, while MAHC leads on SHD. In my results, HC, TABU, and GES share the top position across all three metrics, while SaiyanH performs among the worst for BSF and F1 — the opposite of the manual's findings.

The most striking reversal concerns SaiyanH: it ranks last in the manual for SHD (55.22) yet produces the joint-best SHD in my results (18.5 alongside MAHC). Conversely, MAHC — the manual's SHD leader — ties for the worst SHD in my dataset.

This inconsistency was not fully expected, but it is explainable. Two factors dominate. First, my scores show near-complete ties: HC, TABU, and GES produce identical BSF, SHD, and F1 values, meaning the ranking differences are statistically meaningless — the algorithms converge on the same poor local solution rather than exhibiting genuinely different search behaviour. Second, the proxy variables (`heating_activity`, `greenhouse_activity`) create a near-deterministic dependency chain that collapses the effective search space, removing the structural complexity that distinguishes algorithm performance in the manual's benchmark networks. With a simpler, more degenerate graph topology, the algorithmic differences that drive the manual's rankings simply do not manifest.
