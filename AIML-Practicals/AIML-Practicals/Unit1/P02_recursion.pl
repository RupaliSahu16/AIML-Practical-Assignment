% Practical 2: Arithmetic, Factorial, Fibonacci
arithmetic(A, B) :-
    S is A+B, D is A-B, P is A*B, Q is A/B, M is A mod B,
    format("Sum=~w Diff=~w Product=~w Quotient=~2f Mod=~w~n", [S,D,P,Q,M]).

factorial(0, 1).
factorial(N, F) :- N > 0, M is N-1, factorial(M, G), F is N*G.

fib(0, 0).
fib(1, 1).
fib(N, F) :- N > 1, A is N-1, B is N-2, fib(A, X), fib(B, Y), F is X+Y.

fib_series(N, L) :- Last is N-1, findall(F, (between(0, Last, I), once(fib(I, F))), L).

main :- arithmetic(17, 5),
        once(factorial(5, F)), format("Factorial of 5 = ~w~n", [F]),
        fib_series(10, L), format("Fibonacci: ~w~n", [L]).
