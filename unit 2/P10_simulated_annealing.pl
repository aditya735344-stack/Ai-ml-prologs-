% Practical 10: Simulated Annealing vs Hill Climbing
:- initialization(main).

% value(X, Height): x=2 is a local max, x=8 is the global max
value(0,1). value(1,3). value(2,5). value(3,4). value(4,2).
value(5,3). value(6,6). value(7,8). value(8,10). value(9,7).

neighbour(X, N) :- (X > 0, N is X - 1) ; (X < 9, N is X + 1).

hill(X, Best) :-
    value(X, V),
    ( neighbour(X, N), value(N, VN), VN > V -> hill(N, Best) ; Best = X ).

anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best, Result) :-
    findall(N, neighbour(X, N), Ns), random_member(Next, Ns),
    value(X, V), value(Next, VN), D is VN - V,
    ( (D > 0 ; random(R), R < exp(D / T)) -> New = Next ; New = X ),
    value(New, NV), value(Best, BV),
    ( NV > BV -> NewBest = New ; NewBest = Best ),
    T1 is T * 0.97,
    anneal(New, T1, NewBest, Result).

main :-
    set_random(seed(1)),
    hill(0, H), value(H, VH), format("Hill Climbing: x=~w value=~w~n", [H, VH]),
    anneal(0, 20.0, 0, S), value(S, VS), format("Simulated Annealing: x=~w value=~w~n", [S, VS]).
