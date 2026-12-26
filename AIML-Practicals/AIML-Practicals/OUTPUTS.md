# Sample outputs

## Practical 1: Create a simple Knowledge Base using facts, predicates, clauses, and goals (Student-Course Database)
```
rupali is enrolled in ai
rupali is enrolled in python
aman is enrolled in dbms
neha is enrolled in ai
rupali studies ai with neha
```

## Practical 2: Implement arithmetic operations, Factorial, and Fibonacci Series using recursion
```
Sum=22 Diff=12 Product=85 Quotient=3.40 Mod=2
Factorial of 5 = 120
Fibonacci: [0,1,1,2,3,5,8,13,21,34]
```

## Practical 3: Perform append, reverse, member search, and list length operations
```
Append: [1,2,3,4]
Reverse: [4,3,2,1]
3 found
Length: 4
```

## Practical 4: Develop a timetable database and answer queries regarding faculty, subjects, and classrooms
```
Sharma teaches: [ai]
AI on monday is in r101
AI on tuesday is in r103
Monday 10:00: ai, sharma, r101
Monday 11:00: dbms, verma, r102
```

## Practical 5: Classify students as topper, average, and fail using rule-based reasoning
```
rupali: topper
ravi: topper
aman: average
neha: fail
```

## Practical 6: Implement Breadth-First Search (BFS) to find the shortest path in a graph
```
Shortest path: [a,b,d,g]
```

## Practical 7: Implement Greedy Best-First Search using a heuristic function to find a path in a graph
```
Greedy path: [s,b,d,g]
```

## Practical 8: Implement the A* Search algorithm to find the optimal path using path cost and heuristic estimate
```
Optimal path: [s,a,b,c,g], cost 8
```

## Practical 9: Implement Hill Climbing for optimization problems
```
Best x = 7, f(x) = 50
```

## Practical 10: Solve an optimization problem using Simulated Annealing to escape local optima
```
Hill climbing: x=2 value=6
Simulated annealing: x=8 value=12
```

## Practical 11: Represent a Map-Coloring problem as a CSP and solve it using backtracking search
```
wa = red
nt = green
sa = blue
q = red
nsw = green
v = red
t = red
```

## Practical 12: Solve the N-Queens problem using backtracking to satisfy CSP constraints
```
8-Queens solution: [4,2,7,3,6,8,5,1]
Total solutions: 92
```

## Practical 13: Represent the classic AI Blocks World Problem and check the validity of stacking states
```
State 1: True
State 2: False
State 3: False
```

## Practical 14: Recommend elective courses based on student interests and skills
Sample input: `['ai,', 'maths']`
```
Enter interests/skills (comma separated): Recommended: Machine Learning, Data Analytics
```

## Practical 15: Apply the Resolution Principle and Unification to prove a theorem in First Order Logic
```
Mortal(Socrates) is PROVED
```

## Practical 16: Represent knowledge using a Semantic Network and infer new facts using Forward Chaining
```
Inferred facts:
  Bird can Breathe
  Canary can Breathe
  Canary can Fly
  Canary is_a Animal
  Tweety can Breathe
  Tweety can Fly
  Tweety is_a Animal
  Tweety is_a Bird
```

## Practical 17: Create a Legal Eligibility Checker using rule-based reasoning
Sample input: `['20', 'y', 'graduate']`
```
Age: Passed driving test? (y/n): Qualification (school/graduate): Voting: Eligible
Driving (car): Eligible
Graduate-level job: Eligible
```

## Practical 18: Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules
Sample input: `['y', 'y', 'n', 'n', 'n', 'n']`
```
no start? (y/n): lights dim? (y/n): fuel empty? (y/n): overheating? (y/n): coolant low? (y/n): noise braking? (y/n): Diagnosis: Battery is weak or dead
```

## Practical 19: Calculate conditional and posterior probabilities using Bayes' Theorem for a diagnostic scenario
```
P(positive) = 0.0590
P(disease | positive) = 0.1610
P(disease | negative) = 0.0005
```

## Practical 20: Implement a Bayesian Network (e.g., Burglary-Alarm problem) to compute joint probabilities
```
P(J, M, A, not B, not E) = 0.000628
P(Burglary | John and Mary call) = 0.2842
```

## Practical 21: Handle uncertain reasoning using confidence values and probability weights
```
flu: confidence 0.666
cold: confidence 0.180
```

## Practical 22: Predict weather conditions using probabilistic/Bayesian reasoning based on observations
```
humidity=high, temp=low -> rain (88.89%)
humidity=normal, temp=high -> sunny (88.89%)
```

## Practical 23: Implement a 3x3 Tic-Tac-Toe game-playing agent using Min-Max game-tree heuristics
Sample input: `['5', '1', '2', '3', '4', '6', '7', '8', '9']`
```
1 | 2 | 3
4 | 5 | 6
7 | 8 | 9

Your move (1-9): 1 | 2 | 3
4 | X | 6
7 | 8 | O

Your move (1-9): X | 2 | 3
4 | X | 6
O | 8 | O

Your move (1-9): X | X | 3
4 | X | 6
O | O | O

O wins
```

## Practical 24: Implement Alpha-Beta Pruning to improve the efficiency of Min-Max search on a game tree
```
Min-Max value: 5 | leaves checked: 8
Alpha-Beta value: 5 | leaves checked: 5
```

## Practical 25: Develop a simple Naive Bayes classifier for a small dataset
```
Prediction: Pass
Probabilities [fail, pass]: [0. 1.]
```

## Practical 26: Apply Min-Max Scaling and Standardization techniques to numerical data
```

Min-Max:
     age  salary
0  0.000   0.000
1  0.182   0.154
2  0.318   0.262
3  0.545   0.538
4  1.000   1.000

Standardized:
     age  salary
0 -1.186  -1.111
1 -0.659  -0.674
2 -0.264  -0.367
3  0.395   0.420
4  1.713   1.732
```

## Practical 27: Predict examination outcomes using attendance and internal assessment data
```
attendance=82, internal=20 -> Pass
attendance=45, internal=9 -> Fail
```

## Practical 28: Demonstrate the Bias-Variance tradeoff by testing a classifier with varying thresholds/constraints
```
Depth  Train  Test
1      0.804  0.800
3      0.889  0.883
5      0.918  0.900
8      0.968  0.875
None   1.000  0.850
Low depth underfits (high bias); unlimited depth overfits (high variance).
```

## Practical 29: Calculate the accuracy of a classifier using a confusion matrix (TP, TN, FP, FN)
```
TP=4 TN=4 FP=1 FN=1
Accuracy = 80.00%
```

## Practical 30: Implement a rule-based/distance-based classifier for loan approval and evaluate it with precision, recall, and F1-score
```
Precision=1.00 Recall=0.83 F1=0.91
```
