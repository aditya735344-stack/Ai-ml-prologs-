% Practical 4: College Timetable Knowledge Base
:- initialization(main).

% class(Subject, Faculty, Room, Day, Time)
class(ai,   sharma, r101, monday,  '10:00').
class(dbms, verma,  r102, monday,  '11:00').
class(os,   gupta,  r101, tuesday, '10:00').
class(java, sharma, lab1, tuesday, '12:00').

main :-
    class(ai, F, R, _, _), format("AI faculty: ~w, room: ~w~n", [F, R]),
    findall(S, class(S, sharma, _, _, _), L1), format("Subjects of Sharma: ~w~n", [L1]),
    findall(S-T, class(S, _, r101, _, T), L2), format("Classes in r101: ~w~n", [L2]),
    findall(S-Fc, class(S, Fc, _, monday, _), L3), format("Monday classes: ~w~n", [L3]).
