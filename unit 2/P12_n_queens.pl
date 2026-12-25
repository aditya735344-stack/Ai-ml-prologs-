% Practical 12: N-Queens using backtracking
:- initialization(main).

queens(N, Qs) :- numlist(1, N, Rows), place(Rows, [], Qs).

place([], Qs, Qs).
place(Rows, Placed, Qs) :-
    select(Q, Rows, Rest),
    safe(Q, Placed, 1),
    place(Rest, [Q|Placed], Qs).

safe(_, [], _).
safe(Q, [Q1|Others], D) :-
    abs(Q - Q1) =\= D,
    D1 is D + 1,
    safe(Q, Others, D1).

show(Qs, N) :-
    forall(member(Q, Qs),
           (forall(between(1, N, C), (C =:= Q -> write('Q ') ; write('. '))), nl)).

main :- queens(8, Qs), !, format("Solution: ~w~n", [Qs]), show(Qs, 8).
