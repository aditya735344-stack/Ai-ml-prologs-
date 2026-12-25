% Practical 3: List operations
:- initialization(main).

app([], L, L).
app([H|T], L, [H|R]) :- app(T, L, R).

rev([], []).
rev([H|T], R) :- rev(T, RT), app(RT, [H], R).

search(X, [X|_]).
search(X, [_|T]) :- search(X, T).

len([], 0).
len([_|T], N) :- len(T, M), N is M + 1.

main :-
    app([1,2,3], [4,5], A), format("Append: ~w~n", [A]),
    rev(A, R), format("Reverse: ~w~n", [R]),
    ( search(3, A) -> writeln('3 found') ; writeln('3 not found') ),
    len(A, N), format("Length: ~w~n", [N]).
