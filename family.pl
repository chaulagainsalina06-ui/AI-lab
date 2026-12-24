% Task 3: Family Knowledge Base

% Gender facts
male(hari).
female(sita).
male(ram).

% Parent facts
parent(ram, aron).
parent(sita, aron).

parent(ram, leyana).
parent(sita, leyana).

parent(hari, ram).

% Grandparent rule
grandparent(X, Z) :-
    parent(X, Y),
    parent(Y, Z).

% Father rule
father(X, Y) :-
    male(X),
    parent(X, Y).

% Mother rule
mother(X, Y) :-
    female(X),
    parent(X, Y).
