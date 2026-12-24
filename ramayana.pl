% Task 2: Ramayana Knowledge Base

% Characters
character(ram).
character(ravan).
character(sita).

% Relationships
loves(ram, sita).
loves(sita, ram).
loves(ravan, sita).

% Jealousy rule
jealous(X, Y) :-
    loves(X, sita),
    loves(Y, sita),
    X \= Y,
    \+ loves(sita, X).
