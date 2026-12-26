% Practical 5: Student performance analysis
marks(rupali, 88). marks(aman, 62). marks(neha, 35). marks(ravi, 75).

result(S, topper)  :- marks(S, M), M >= 75.
result(S, average) :- marks(S, M), M >= 40, M < 75.
result(S, fail)    :- marks(S, M), M < 40.

main :- forall(result(S, R), format("~w: ~w~n", [S, R])).
