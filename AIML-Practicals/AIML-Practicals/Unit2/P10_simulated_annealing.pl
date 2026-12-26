% Practical 10: Simulated Annealing vs Hill Climbing
% Landscape: local maximum at x=2, global maximum at x=8
v(0,1). v(1,4). v(2,6). v(3,4). v(4,3). v(5,5). v(6,7). v(7,9). v(8,12). v(9,8). v(10,2).

neighbour(X, N) :- A is X-1, B is X+1,
    findall(Y, (member(Y,[A,B]), v(Y,_)), L), random_member(N, L).

hill(X, Best) :- v(X,V), A is X-1, B is X+1,
    findall(W-Y, (member(Y,[A,B]), v(Y,W), W > V), L),
    ( L = [] -> Best = X ; max_member(_-Y2, L), hill(Y2, Best) ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best, Result) :-
    neighbour(X, N), v(X,VX), v(N,VN), D is VN-VX,
    ( (D > 0 ; random_float < exp(D/T)) -> Next = N ; Next = X ),
    v(Next,VNext), v(Best,VB),
    ( VNext > VB -> NewBest = Next ; NewBest = Best ),
    T1 is T*0.99,
    anneal(Next, T1, NewBest, Result).

main :- set_random(seed(1)),
    hill(0, H), v(H,VH), format("Hill climbing: x=~w value=~w~n", [H,VH]),
    anneal(0, 10.0, 0, S), v(S,VS), format("Simulated annealing: x=~w value=~w~n", [S,VS]).
