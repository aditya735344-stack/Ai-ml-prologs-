% Practical 11: Map Coloring (Australia map) as CSP with backtracking
:- initialization(main).

color(red). color(green). color(blue).

solve([WA,NT,SA,Q,NSW,V,T]) :-
    color(WA),
    color(NT),  NT \== WA,
    color(SA),  SA \== WA, SA \== NT,
    color(Q),   Q \== NT,  Q \== SA,
    color(NSW), NSW \== Q, NSW \== SA,
    color(V),   V \== NSW, V \== SA,
    color(T).

main :-
    solve(S), !,
    pairs_keys_values(P, ['WA','NT','SA','Q','NSW','V','T'], S),
    forall(member(R-C, P), format("~w = ~w~n", [R, C])).
