% Practical 12: N-Queens with backtracking
queens(N, Qs) :- numlist(1, N, Rows), place(Rows, [], Qs).

place([], Qs, Qs).
place(Rows, Placed, Qs) :-
    select(R, Rows, Rest), safe(R, Placed, 1),
    place(Rest, [R|Placed], Qs).

safe(_, [], _).
safe(R, [Q|Qs], D) :- abs(R-Q) =\= D, D1 is D+1, safe(R, Qs, D1).

main :- once(queens(8, Q)), format("8-Queens solution: ~w~n", [Q]),
        findall(S, queens(8,S), All), length(All, N), format("Total solutions: ~w~n", [N]).
