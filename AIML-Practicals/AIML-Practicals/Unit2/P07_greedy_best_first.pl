% Practical 7: Greedy Best-First Search
edge(s,a). edge(s,b). edge(a,c). edge(b,d). edge(c,g). edge(d,g).
h(s,7). h(a,5). h(b,3). h(c,2). h(d,1). h(g,0).

greedy(Start, Goal, Path) :- h(Start,H), search([H-[Start]], Goal, [], R), reverse(R, Path).

search([_-[Goal|T]|_], Goal, _, [Goal|T]) :- !.
search([_-[N|T]|Open], Goal, Closed, Result) :-
    findall(HM-[M,N|T], (edge(N,M), \+ memberchk(M,Closed), h(M,HM)), Children),
    append(Children, Open, All), keysort(All, Sorted),
    search(Sorted, Goal, [N|Closed], Result).

main :- greedy(s, g, P), format("Greedy path: ~w~n", [P]).
