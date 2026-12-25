% Practical 7: Greedy Best-First Search
:- initialization(main).

edge(s, a). edge(s, b). edge(a, c). edge(a, d).
edge(b, e). edge(e, g). edge(d, g).

% heuristic: estimated distance to goal g
h(s, 10). h(a, 7). h(b, 6). h(c, 8). h(d, 4). h(e, 2). h(g, 0).

greedy(Start, Goal, Path) :- h(Start, H), search([H-[Start]], Goal, R), reverse(R, Path).

search([_-[Goal|T]|_], Goal, [Goal|T]) :- !.
search([_-[N|T]|Rest], Goal, Result) :-
    findall(H-[M,N|T], (edge(N, M), \+ member(M, [N|T]), h(M, H)), New),
    append(Rest, New, All),
    keysort(All, Sorted),
    search(Sorted, Goal, Result).

main :- greedy(s, g, P), format("Path: ~w~n", [P]).
