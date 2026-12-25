% Practical 9: Hill Climbing, maximize f(x) = -(x-5)^2 + 25
:- initialization(main).

f(X, Y) :- Y is -(X - 5) * (X - 5) + 25.

climb(X, Best) :-
    L is X - 1, R is X + 1,
    f(X, Y), f(L, YL), f(R, YR),
    format("x = ~w, f(x) = ~w~n", [X, Y]),
    ( YR > Y -> climb(R, Best)
    ; YL > Y -> climb(L, Best)
    ; Best = X ).

main :- climb(0, B), f(B, V), format("Optimum: x = ~w, value = ~w~n", [B, V]).
