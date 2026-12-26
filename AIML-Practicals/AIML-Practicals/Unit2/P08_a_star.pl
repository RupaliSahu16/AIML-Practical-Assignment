% Practical 8: A* Search, f = g + h
edge(s,a,1). edge(s,b,4). edge(a,b,2). edge(a,c,5). edge(a,g,12). edge(b,c,2). edge(c,g,3).
h(s,7). h(a,6). h(b,4). h(c,2). h(g,0).

astar(Start, Goal, Path, Cost) :-
    h(Start,H), search([H-(0-[Start])], Goal, [], R, Cost), reverse(R, Path).

search([_-(G-[Goal|T])|_], Goal, _, [Goal|T], G) :- !.
search([_-(_-[N|_])|Open], Goal, Closed, P, C) :- memberchk(N, Closed), !,
    search(Open, Goal, Closed, P, C).
search([_-(G-[N|T])|Open], Goal, Closed, P, C) :-
    findall(F-(G1-[M,N|T]),
            (edge(N,M,W), h(M,H), G1 is G+W, F is G1+H), Children),
    append(Children, Open, All), keysort(All, Sorted),
    search(Sorted, Goal, [N|Closed], P, C).

main :- astar(s, g, P, C), format("Optimal path: ~w, cost ~w~n", [P, C]).
