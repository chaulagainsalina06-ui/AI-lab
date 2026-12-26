% Graph of Kathmandu Valley using Prolog

% Direct road connections
connected(kathmandu, chabahil).
connected(kathmandu, koteshwor).
connected(chabahil, boudha).
connected(boudha, jorpati).
connected(jorpati, gokarneshwor).
connected(koteshwor, thimi).
connected(thimi, bhaktapur).
connected(koteshwor, patan).
connected(patan, satdobato).
connected(satdobato, godawari).

% Bidirectional roads
road(X, Y) :-
    connected(X, Y).

road(X, Y) :-
    connected(Y, X).

% Find a path
path(Start, Destination, Path) :-
    travel(Start, Destination, [Start], ReversePath),
    reverse(ReversePath, Path).

% Base case
travel(X, X, Visited, Visited).

% Recursive case
travel(X, Y, Visited, Path) :-
    road(X, Z),
    \+ member(Z, Visited),
    travel(Z, Y, [Z|Visited], Path).
