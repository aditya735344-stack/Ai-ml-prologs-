% Practical 1 (classic Visual Prolog 5.2 syntax)
domains
    name, course = symbol

predicates
    nondeterm enrolled(name, course)

clauses
    enrolled(rahul, ai).
    enrolled(priya, ai).
    enrolled(priya, dbms).
    enrolled(aman, dbms).

goal
    enrolled(Student, ai).
