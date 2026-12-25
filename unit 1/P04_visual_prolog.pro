% Practical 4 (classic Visual Prolog 5.2 syntax)
domains
    subject, faculty, room = symbol

predicates
    nondeterm class(subject, faculty, room)

clauses
    class(ai, sharma, r101).
    class(dbms, verma, r102).
    class(os, gupta, r101).
    class(java, sharma, lab1).

goal
    class(Subject, sharma, Room).
