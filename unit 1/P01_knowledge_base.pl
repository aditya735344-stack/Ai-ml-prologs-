% Practical 1: Student-Course Knowledge Base
:- initialization(main).

% facts
student(rahul).
student(priya).
student(aman).
course(ai).
course(dbms).
enrolled(rahul, ai).
enrolled(priya, ai).
enrolled(priya, dbms).
enrolled(aman, dbms).

% rule (clause)
classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X \== Y.

% goals
main :-
    findall(S, enrolled(S, ai), L1), write('Students in AI: '), write(L1), nl,
    findall(C, enrolled(priya, C), L2), write('Courses of Priya: '), write(L2), nl,
    findall(Y, classmates(rahul, Y), L3), write('Classmates of Rahul: '), write(L3), nl.
