% Practical 1: Student-Course knowledge base
student(rupali). student(aman). student(neha).
course(ai). course(dbms). course(python).
enrolled(rupali, ai). enrolled(rupali, python).
enrolled(aman, dbms).  enrolled(neha, ai).

classmates(A, B, C) :- enrolled(A, C), enrolled(B, C), A \== B.

% Goal
main :- forall(enrolled(S, C), format("~w is enrolled in ~w~n", [S, C])),
        forall(classmates(rupali, X, C), format("rupali studies ~w with ~w~n", [C, X])).
