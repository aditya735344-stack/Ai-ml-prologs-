% Practical 6: BFS shortest path
:- initialization(main).

edge(a, b). edge(a, c). edge(b, d). edge(c, e).
edge(d, f). edge(e, f). edge(c, f).

connected(X, Y) :- edge(X, Y) ; edge(Y, X).

% queue stores paths (reversed)
bfs(Start, Goal, Path) :- bfs_queue([[Start]], Goal, R), reverse(R, Path).

bfs_queue([[Goal|T]|_], Goal, [Goal|T]) :- !.
bfs_queue([[Node|T]|Rest], Goal, Result) :-
    findall([Next,Node|T],
            (connected(Node, Next), \+ member(Next, [Node|T])),
            NewPaths),
    append(Rest, NewPaths, Queue),
    bfs_queue(Queue, Goal, Result).

main :- bfs(a, f, P), format("Shortest path a to f: ~w~n", [P]).
