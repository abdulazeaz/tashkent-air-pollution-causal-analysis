```
run:
____________________________ Evaluation _____________________________
Nodes in DAGtrue: 11
Sample size in trainingData: 730
Arcs in DAGtrue: 17
Direct independencies in DAGtrue: 38
Arcs in DAGlearned: 10
Direct independencies in DAGlearned: 45
Acyclic graph: true
_______________________ DAG Confusion Matrix ________________________
Arcs discovered (TP) [DAG]: 4.0
Partial arcs discovered (partial-TP) [DAG]: 1.0
False arcs discovered (FP) [DAG]: 5.0
Direct independencies discovered (TN) [DAG]: 33.0
Arcs not discovered (FN) [DAG]: 12.5. [NOTE: # of edges missed is 12.0]
______________________ CPDAG Confusion Matrix _______________________
Arcs discovered (TP) [CPDAG]: 2.0
Partial arcs discovered (partial-TP) [CPDAG]: 3.0
False arcs discovered (FP) [CPDAG]: 5.0
Direct independencies discovered (TN) [CPDAG]: 33.0
Arcs not discovered (FN) [CPDAG]: 13.5. [NOTE: # of edges missed is 12.0]
____________________________ DAG metrics ____________________________
Precision score [DAG]: 0.450
Recall score [DAG]: 0.265
F1 score [DAG]: 0.333
SHD score [DAG]: 17.500
DDM score [DAG]: -0.765
BSF score [DAG]: 0.133
# of independent graphical fragments: 1 (includes 0 single-state variables)
___________________________ CPDAG metrics ___________________________
Precision score [CPDAG]: 0.350
Recall score [CPDAG]: 0.206
F1 score [CPDAG]: 0.259
SHD score [CPDAG]: 18.500
DDM score [CPDAG]: -0.882
BSF score [CPDAG]: 0.074
# of independent graphical fragments: 1 (includes 0 single-state variables)
____________________ Inference-based evaluation _____________________
LL for graph [log2]: -6651.069
BIC score [log2] -6993.493
# of free parameters 72
BUILD SUCCESSFUL (total time: 28 seconds)
```