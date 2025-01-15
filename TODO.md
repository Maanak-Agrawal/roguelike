Rework chunks. Make them work properly and optimize them -> Also not necessary
Maybe look into quadtrees for collision look ups -> Not necessary
Figure it out, the whole system is very confusing currently.

Go through every section of code. Revert back to when chunks werent being used.

Im thinking about it, chunks are useless... they would only be used to find enemies on screen.
We can find enemies on screen easily via for loops and dictionary.

Have everything above done by mid Febuary (maybe like Valentines)

BEFORE MOVING ON TO THIS (below). DO ^^^:

1) Add pathfinding capabilities into the tiles (mostly built)
  create edge system
  use tiles as nodes

  add to changeType function in tiles (add logic to modify graph)

  add heuristic function into edges

2) GBFS and A*
  GBFS goes in dumb enemies
  A* go in strong enemy

enemy sends pathfinding the tile its is above, and the tile the player is above

