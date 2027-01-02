% A single paced beat. Each excited patch has a finite depolarizing reserve.
% Registration of the second input triggers an all-or-none local response.
% Neither the reserve nor the transfer rate has physical units.
cell(wall).
cell(ready(B, Q)) :- between(2, 6, B), between(0, 1, Q).
cell(fired(N)) :- between(0, 6, N).

% Faster transfer while more source current is available. Each transfer
% draws from the same pool, whichever of the resting neighbours receives it.
fired(N) + ready(B, 0) => fired(M) + ready(B, 1) @ N :-
    N > 0, M is N - 1.
fired(N) + ready(B, 1) => fired(M) + fired(B) @ N :-
    N > 0, M is N - 1.

% Fired patches never return to rest during this one beat. Walls are inert.
init(ready(6, 0), 1).
