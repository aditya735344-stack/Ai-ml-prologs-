% Practical 8: A* Search  (f = g + h)
:- initialization(main).

edge(s, a, 1). edge(s, b, 4). edge(a, b, 2). edge(a, c, 5).
edge(a, d, 12). edge(b, c, 2). edge(c, d, 3).

h(s, 7). h(a, 6). h(b, 4). h(c, 2). h(d, 0).

astar(Start, Goal, Path, Cost) :-
    h(Start, H), search([H-0-[Start]], Goal, R, Cost), reverse(R, Path).

search([_-G-[Goal|T]|_], Goal, [Goal|T], G) :- !.
search([_-G-[N|T]|Rest], Goal, Path, Cost) :-
    findall(F1-G1-[M,N|T],
            (edge(N, M, C), \+ member(M, [N|T]), G1 is G + C, h(M, H), F1 is G1 + H),
            New),
    append(Rest, New, All),
    sort(0, @=<, All, Sorted),
    search(Sorted, Goal, Path, Cost).

main :- astar(s, d, P, C), format("Optimal path: ~w, cost: ~w~n", [P, C]).
