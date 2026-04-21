```
run:
________________________ Training data info _________________________
Variables: 11
Sample size: 730
____________________ Knowledge-based constraints ____________________
Directed edge constraints specified: 16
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
Running HC with settings:
    a) Initial graph: Empty
    b) BIC log: 2
    c) Level of pruning during CPSs pre-processing: 0
    d) Maximum node in-degree during CPSs pre-processing: 1
Entering score-based learning HC search...
Storing CPSs with 0 parents...
Storing CPSs with 0 parents completed. Stored 11 zero-parent CPSs.
Storing CPSs with 1 parent...
Storing CPSs with 1 parent completed. Stored 110 one-parent CPSs.
HC search completed.
Structure learning elapsed time: 0 seconds.
____________________________ Evaluation _____________________________
Nodes in DAGtrue: 11
Sample size in trainingData: 730
Arcs in DAGtrue: 17
Direct independencies in DAGtrue: 38
Arcs in DAGlearned: 20
Direct independencies in DAGlearned: 35
Acyclic graph: true
_______________________ DAG Confusion Matrix ________________________
Arcs discovered (TP) [DAG]: 15.0
Partial arcs discovered (partial-TP) [DAG]: 0.0
False arcs discovered (FP) [DAG]: 5.0
Direct independencies discovered (TN) [DAG]: 33.0
Arcs not discovered (FN) [DAG]: 2.0. [NOTE: # of edges missed is 2.0]
______________________ CPDAG Confusion Matrix _______________________
Arcs discovered (TP) [CPDAG]: 15.0
Partial arcs discovered (partial-TP) [CPDAG]: 0.0
False arcs discovered (FP) [CPDAG]: 5.0
Direct independencies discovered (TN) [CPDAG]: 33.0
Arcs not discovered (FN) [CPDAG]: 2.0. [NOTE: # of edges missed is 2.0]
____________________________ DAG metrics ____________________________
Precision score [DAG]: 0.750
Recall score [DAG]: 0.882
F1 score [DAG]: 0.811
SHD score [DAG]: 7.000
DDM score [DAG]: 0.471
BSF score [DAG]: 0.751
# of independent graphical fragments: 1 (includes 0 single-state variables)
___________________________ CPDAG metrics ___________________________
Precision score [CPDAG]: 0.750
Recall score [CPDAG]: 0.882
F1 score [CPDAG]: 0.811
SHD score [CPDAG]: 7.000
DDM score [CPDAG]: 0.471
BSF score [CPDAG]: 0.751
# of independent graphical fragments: 1 (includes 0 single-state variables)
____________________ Inference-based evaluation _____________________
LL for graph [log2]: -6327.326
BIC score [log2] -11073.691
# of free parameters 998
BUILD SUCCESSFUL (total time: 16 seconds)

```