```
run:
________________________ Training data info _________________________
Variables: 11
Sample size: 730
____________________ Knowledge-based constraints ____________________
Directed edge constraints specified: 0
Temporal variables specified: 0 over 0 tiers.
Prohibit edges between variables of the same tier: false
Undirected edge constraints specified: 0
Forbidden edges specified: 0
Input graph relationships specified: 0
Target variables specified: 0.
Decision nodes specified: 0.
Utility nodes specified: 0.
Variables are relevant (no disjoing subgraphs): false
________________________ Structure learning _________________________
Running MAHC with settings:
    a) Initial graph: Empty
    b) BIC log: 2
    c) Level of pruning during CPS pre-processing: 3
    d) Maximum node in-degree during CPS pre-processing: 3
Entering score-based learning MAHC search...
Storing CPSs with 0 parents...
Storing CPSs with 0 parents completed. Stored 11 zero-parent CPSs.
Storing CPSs with 1 parent...
Storing CPSs with 1 parent completed. Stored 110 one-parent CPSs.
Storing CPSs with 2 parents...
Storing CPSs with 2 parents completed. Stored 226 two-parent CPSs.
Storing CPSs with 3 parents...
Storing CPSs with 3 parents completed. Stored 5 three-parent CPSs.
Level 1 Pruning [Enabled]: pruned off 40 arcs out of 110; i.e., 36.364%.
Level 2 Pruning [Enabled]: pruned off 54 arcs out of 110; i.e., 49.091%.
Level 3 Pruning [Enabled]: pruned off 3 arcs out of 110; i.e., 2.727%.
Total arcs pruned off: 97 out of 110; i.e., 88.182%.
MAHC search completed.
Structure learning elapsed time: 0 seconds total (CSP pre-processing = 0 secs, Structure learning = 0 secs).
____________________________ Evaluation _____________________________
Nodes in DAGtrue: 11
Sample size in trainingData: 730
Arcs in DAGtrue: 17
Direct independencies in DAGtrue: 38
Arcs in DAGlearned: 9
Direct independencies in DAGlearned: 46
Acyclic graph: true
_______________________ DAG Confusion Matrix ________________________
Arcs discovered (TP) [DAG]: 2.0
Partial arcs discovered (partial-TP) [DAG]: 2.0
False arcs discovered (FP) [DAG]: 5.0
Direct independencies discovered (TN) [DAG]: 33.0
Arcs not discovered (FN) [DAG]: 14.0. [NOTE: # of edges missed is 13.0]
______________________ CPDAG Confusion Matrix _______________________
Arcs discovered (TP) [CPDAG]: 3.0
Partial arcs discovered (partial-TP) [CPDAG]: 1.0
False arcs discovered (FP) [CPDAG]: 5.0
Direct independencies discovered (TN) [CPDAG]: 33.0
Arcs not discovered (FN) [CPDAG]: 13.5. [NOTE: # of edges missed is 13.0]
____________________________ DAG metrics ____________________________
Precision score [DAG]: 0.333
Recall score [DAG]: 0.176
F1 score [DAG]: 0.231
SHD score [DAG]: 19.000
DDM score [DAG]: -0.941
BSF score [DAG]: 0.045
# of independent graphical fragments: 3 (includes 0 single-state variables)
___________________________ CPDAG metrics ___________________________
Precision score [CPDAG]: 0.389
Recall score [CPDAG]: 0.206
F1 score [CPDAG]: 0.269
SHD score [CPDAG]: 18.500
DDM score [CPDAG]: -0.882
BSF score [CPDAG]: 0.074
# of independent graphical fragments: 3 (includes 0 single-state variables)
____________________ Inference-based evaluation _____________________
LL for graph [log2]: -6819.021
BIC score [log2] -7166.200
# of free parameters 73
BUILD SUCCESSFUL (total time: 8 seconds)

```