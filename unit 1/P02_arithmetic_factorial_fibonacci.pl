% Practical 2: Arithmetic, Factorial, Fibonacci
:- initialization(main).

arithmetic(A, B) :-
    S is A + B, D is A - B, P is A * B, Q is A / B, M is A mod B,
    format("Sum=~w Diff=~w Prod=~w Div=~w Mod=~w~n", [S, D, P, Q, M]).

factorial(0, 1).
factorial(N, F) :- N > 0, N1 is N - 1, factorial(N1, F1), F is N * F1.

fib(0, 0).
fib(1, 1).
fib(N, F) :- N > 1, N1 is N - 1, N2 is N - 2, fib(N1, F1), fib(N2, F2), F is F1 + F2.

main :-
    arithmetic(20, 6),
    factorial(5, F), format("Factorial of 5 = ~w~n", [F]),
    findall(X, (between(0, 9, I), fib(I, X)), L),
    format("Fibonacci series: ~w~n", [L]).
