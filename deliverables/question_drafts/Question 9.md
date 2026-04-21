
> *The tasks enumerated below refer to the subtasks under Task 5 described on pages 8-10.*
> 1. *Provide a screen capture of your network (see subtask 4).*
> 2. *Present and explain the results on Classification Accuracy (see subtask 6).*
> 3. *Present and explain the Confusion Matrix (see subtask 6).*
> 4. *Present and explain the ROC Curve (see subtask 6).*

**[Maximum number of words: 300]**
**[Marks: 10]**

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

For `aqi_category`, the model correctly classifies most `a_moderate` cases (372/458) but completely fails on `a_unhealthy` (0/42), `a_good` (0/77), and `a_very_unhealthy` (0/2). These are misclassified predominantly as `a_moderate` or `a_unhealthy_for_sensitive_groups`. This reflects class imbalance — moderate days dominate the dataset, biasing the model toward the majority class.

For `pm25_level`, the dominant range `a_12_35_5` is well-predicted (430/481), while extreme ranges `a_0_12` (0/28) and `a_150_5_250_5` (0/2) are entirely missed, again due to class imbalance and sparse representation of extreme pollution events.

---

### 4. ROC Curve

![[ROC_Curve_aqi_category.png]]

![[ROC_Curve_aqi_good.png]]

The ROC curves for `aqi_category` show AUC of **0.819** for `a_unhealthy_for_sensitive_groups` and **0.763** for `a_good`. Both exceed the 0.5 random baseline, indicating the model has genuine discriminative ability despite poor classification accuracy on minority classes. The higher AUC for `a_unhealthy_for_sensitive_groups` reflects that this class is more represented in training data than `a_good`, giving the model more signal to learn from.

---
