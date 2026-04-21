

> *Complete Table Q3 below with the results you have obtained by applying each of the algorithms to your data set during Task 4. Compare your CPDAG scores produced by F1, SHD and BSF with the corresponding CPDAG scores shown in Table 3.1 (page 13) in the Bayesys manual. Specifically, are your scores mostly lower, similar, or higher compared to those shown in Table 3.1 in the manual? Why do you think this is? Is this the result you expected? Explain why.*

**\[Maximum number of words: 250\]**
**\[Marks: 10\]**

---
### Table from Bayesys Manual
| **Network**          | **Nodes** | **Edges** | **Sample size** | **HC (BSF)** | **HC (SHD)** | **HC (F1)** | **HC (RT)** | **HC (BIC)**  | **TABU (BSF)** | **TABU (SHD)** | **TABU (F1)** | **TABU (RT)** | **TABU (BIC)** | **GES (BSF)** | **GES (SHD)** | **GES (F1)** | **GES (RT)** | **GES (BIC)** | **SaiyanH (BSF)** | **SaiyanH (SHD)** | **SaiyanH (F1)** | **SaiyanH (RT)** | **SaiyanH (BIC)** | **MAHC (BSF)** | **MAHC (SHD)** | **MAHC (F1)** | **MAHC (RT)** | **MAHC (BIC)** |
| -------------------- | --------- | --------- | --------------- | ------------ | ------------ | ----------- | ----------- | ------------- | -------------- | -------------- | ------------- | ------------- | -------------- | ------------- | ------------- | ------------ | ------------ | ------------- | ----------------- | ----------------- | ---------------- | ---------------- | ----------------- | -------------- | -------------- | ------------- | ------------- | -------------- |
| **Sports**           | 9         | 15        | $10^2$          | 0.067        | 14           | 0.118       | 0           | -1990.3       | 0.067          | 14             | 0.118         | 0             | -1990.3        | 0.067         | 14            | 0.118        | 0            | -1990.3       | 0.419             | 9                 | 0.519            | 0                | -5200.8           | 0.067          | 14             | 0.118         | 0             | -1990.3        |
| **Sports**           | 9         | 15        | $10^3$          | 0.600        | 6            | 0.750       | 0           | -16698.0      | 0.600          | 6              | 0.750         | 0             | -16698.0       | 0.600         | 6             | 0.750        | 0            | -16698.0      | 0.419             | 9                 | 0.609            | 0                | -16857.6          | 0.333          | 10             | 0.500         | 0             | -17115.2       |
| **Sports**           | 9         | 15        | $10^4$          | 0.600        | 6            | 0.750       | 0           | -158258.6     | 0.519          | 7.5            | 0.680         | 0             | -158146.8      | 0.600         | 6             | 0.750        | 0            | -158258.6     | 0.438             | 9                 | 0.615            | 0                | -159037.4         | 0.600          | 6              | 0.750         | 0             | -158258.6      |
| **Sports**           | 9         | 15        | $10^5$          | 1.000        | 0            | 1.000       | 0           | -1550580.0    | 1.000          | 0              | 1.000         | 0             | -1550580.0     | 1.000         | 0             | 1.000        | 0            | -1550580.0    | 1.000             | 0                 | 1.000            | 2                | -1550580.0        | 0.457          | 9              | 0.643         | 2             | -1566413.7     |
| **Average (Sports)** |           |           |                 | **0.567**    | **6.5**      | **0.655**   | **0**       | **-431881.7** | **0.547**      | **6.88**       | **0.637**     | **0**         | **-431853.8**  | **0.567**     | **6.5**       | **0.655**    | **0**        | **-431881.7** | **0.569**         | **6.75**          | **0.686**        | **0.5**          | **-432919**       | **0.364**      | **9.75**       | **0.503**     | **0.5**       | **-435944.5**  |

### Table Q3 — Algorithm Results

| **Algorithm** | **CPDAG (BSF)** | **CPDAG (SHD)** | **CPDAG (F1)** | **LL score** | **BIC score** | **# free params** | **Runtime (s)** |
| ------------- | --------------- | --------------- | -------------- | ------------ | ------------- | ----------------- | --------------- |
| **HC**        | 0.104           | 18.000          | 0.296          | -6573        | -6939.203     | 77                | 8               |
| **TABU**      | 0.104           | 18.000          | 0.296          | -6573        | -6939.203     | 77                | 7               |
| **SaiyanH**   | 0.074           | 18.500          | 0.259          | -6651.069    | -6993.493     | 72                | 8               |
| **MAHC**      | 0.074           | 18.500          | 0.269          | -6819.021    | -7166.200     | 73                | 8               |
| **GES**       | 0.104           | 18.000          | 0.296          | -6573        | -6939.203     | 77                | 7               |

---

### Comparison Tables — Your Results vs Sports Network Average (Bayesys Manual)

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

| Metric | Your Score | Sports Avg | Diff | |
|--------|-----------|------------|------|-|
| BSF | 0.104 | 0.547 | −0.443 | ↓ |
| SHD | 18.000 | 6.880 | +11.120 | ↓ |
| F1 | 0.296 | 0.637 | −0.341 | ↓ |
| BIC | −6939.203 | −431853.8 | +424914.6 | ↑ |
| Runtime (s) | 7 | 0 | +7 | ↓ |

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

### Written answer

Across all five algorithms, my CPDAG scores are consistently and substantially lower than the Sports network averages from Table 3.1. BSF scores range from 0.074 to 0.104, compared to Sports averages of 0.364–0.567. F1 scores (0.259–0.296) fall well below Sports averages (0.503–0.686). SHD scores (18.0–18.5) are significantly higher — indicating more structural errors — than Sports averages (6.5–9.75). BIC is the only metric where my results appear better, but this is misleading: BIC values are less negative purely because my dataset has 730 samples, whereas Sports results at $10^3$ samples already yield BIC around −16,000. The smaller sample produces a smaller absolute BIC, not a better-fit model.

The poor structural recovery has two main causes. First, my dataset relies heavily on proxy variables: `heating_activity` and `greenhouse_activity` are both deterministically derived from `season` and `temperature`, creating near-perfect statistical co-dependencies. Structure learning algorithms cannot distinguish these constructed correlations from genuine causal edges, and tend to recover spurious or reversed edges rather than the true DAG skeleton. Second, with only 730 samples and 10 nodes, the data is relatively sparse relative to the model complexity, limiting the statistical power needed to identify v-structures and orient edges correctly.

This result was largely expected. Real-world datasets with proxy variables and limited sample sizes are known to be harder for structure learning than the clean, purpose-built benchmark networks used in the Bayesys manual. The Sports network, learned from simulated data with known ground truth, represents a more favourable scenario than causal discovery on observational environmental data.
