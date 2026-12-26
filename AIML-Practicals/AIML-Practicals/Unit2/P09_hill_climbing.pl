% Practical 9: Hill Climbing, maximise f(x) = -(x-7)^2 + 50
f(X, Y) :- Y is -(X-7)*(X-7) + 50.

climb(X, Best) :-
    f(X, V), L is X-1, R is X+1, f(L, VL), f(R, VR),
    (  VR > V, VR >= VL -> climb(R, Best)
    ;  VL > V           -> climb(L, Best)
    ;  Best = X ).

main :- climb(0, X), f(X, V), format("Best x = ~w, f(x) = ~w~n", [X, V]).
