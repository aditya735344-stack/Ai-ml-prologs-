% Practical 5: Student Performance Analysis
:- initialization(main).

marks(rahul, 92).
marks(priya, 68).
marks(aman, 30).
marks(neha, 85).

result(S, topper)  :- marks(S, M), M >= 80.
result(S, average) :- marks(S, M), M >= 40, M < 80.
result(S, fail)    :- marks(S, M), M < 40.

main :- forall(result(S, R), format("~w : ~w~n", [S, R])).
