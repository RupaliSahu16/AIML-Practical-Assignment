% Practical 6: BFS shortest path (fewest edges)
edge(a,b). edge(a,c). edge(b,d). edge(c,e). edge(d,g). edge(e,f). edge(f,g).
link(X,Y) :- edge(X,Y) ; edge(Y,X).

bfs(Start, Goal, Path) :- search([[Start]], Goal, [Start], R), reverse(R, Path).

search([[Goal|T]|_], Goal, _, [Goal|T]) :- !.
search([[N|T]|Queue], Goal, Visited, Result) :-
    findall(M, (link(N,M), \+ memberchk(M, Visited)), Found),
    sort(Found, Next),
    findall([M,N|T], member(M, Next), Paths),
    append(Queue, Paths, NewQueue),
    append(Visited, Next, NewVisited),
    search(NewQueue, Goal, NewVisited, Result).

main :- bfs(a, g, P), format("Shortest path: ~w~n", [P]).
