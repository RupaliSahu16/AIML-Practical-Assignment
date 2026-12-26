% Practical 4: College timetable
% class(Day, Time, Subject, Faculty, Room)
class(monday,  '10:00', ai,      sharma, r101).
class(monday,  '11:00', dbms,    verma,  r102).
class(tuesday, '10:00', python,  gupta,  lab1).
class(tuesday, '11:00', ai,      sharma, r103).

teaches(F, S)   :- class(_, _, S, F, _).
room_of(S, D, R) :- class(D, _, S, _, R).

main :- setof(S, teaches(sharma, S), L), format("Sharma teaches: ~w~n", [L]),
        forall(room_of(ai, D, R), format("AI on ~w is in ~w~n", [D, R])),
        forall(class(monday, T, S2, F, R2), format("Monday ~w: ~w, ~w, ~w~n", [T,S2,F,R2])).
