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
Running SaiyanH with settings:
    a) Associational score: MeanMax [Absolute]
    b) Local independence pruning: true
    c) Conditional independence pruning: true
    d) TABU search max escape attempts: |V|
    e) BIC log: 2
Entering Phase 1 [EMSG graph]...
Phase 1 completed.
Entering Phase 2 [constraint-based learning]...
Storing CPSs with 0 parents...
Storing CPSs with 0 parents completed. Stored 11 zero-parent CPSs.
Storing CPSs with 1 parent...
Storing CPSs with 1 parent completed. Stored 110 one-parent CPSs.
Phase 2 completed.
Entering Phase 3 [score-based learning]...
Entering Tabu escape round 1 with 11 attempts to escape.
Score improved at escape attempt 6 to -7005.306804880065
Score improved at escape attempt 7 to -6993.492547681823
Entering Tabu escape round 2 with 11 attempts to escape.
Phase 3 completed.
Arcs randomised during phase 2 constraint-based learning: 0
Structure learning elapsed time: 0 seconds total (Phase 1 = 0 secs, Phase 2 = 0 secs, Phase 3 = 0 secs).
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
BUILD SUCCESSFUL (total time: 8 seconds)

```