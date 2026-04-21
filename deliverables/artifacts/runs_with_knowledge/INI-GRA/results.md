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
Input graph relationships specified: 17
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
Arcs in DAGlearned: 18
Direct independencies in DAGlearned: 37
Acyclic graph: true
_______________________ DAG Confusion Matrix ________________________
Arcs discovered (TP) [DAG]: 13.0
Partial arcs discovered (partial-TP) [DAG]: 2.0
False arcs discovered (FP) [DAG]: 3.0
Direct independencies discovered (TN) [DAG]: 35.0
Arcs not discovered (FN) [DAG]: 3.0. [NOTE: # of edges missed is 2.0]
______________________ CPDAG Confusion Matrix _______________________
Arcs discovered (TP) [CPDAG]: 15.0
Partial arcs discovered (partial-TP) [CPDAG]: 0.0
False arcs discovered (FP) [CPDAG]: 3.0
Direct independencies discovered (TN) [CPDAG]: 35.0
Arcs not discovered (FN) [CPDAG]: 2.0. [NOTE: # of edges missed is 2.0]
____________________________ DAG metrics ____________________________
Precision score [DAG]: 0.778
Recall score [DAG]: 0.824
F1 score [DAG]: 0.800
SHD score [DAG]: 6.000
DDM score [DAG]: 0.471
BSF score [DAG]: 0.745
# of independent graphical fragments: 1 (includes 0 single-state variables)
___________________________ CPDAG metrics ___________________________
Precision score [CPDAG]: 0.833
Recall score [CPDAG]: 0.882
F1 score [CPDAG]: 0.857
SHD score [CPDAG]: 5.000
DDM score [CPDAG]: 0.588
BSF score [CPDAG]: 0.803
# of independent graphical fragments: 1 (includes 0 single-state variables)
____________________ Inference-based evaluation _____________________
LL for graph [log2]: -6355.156
BIC score [log2] -15039.386
# of free parameters 1826
BUILD SUCCESSFUL (total time: 23 seconds)

```