✔️
❌

QUICK PIVOT
1) make the enemies use states. e.g. 'idle' 'aware' 'chasing' 'attack'
  a) do this correctly this time. TYLER PLEASE HELP MEH WITH THIS

have enemies raycast towards the player (the raycast will be the enemies detection distance) ✔️
  if they can see the player: 
    1) Set # of steps ✔️
      a) Move towards point in a radius of the player (for unpredictability) ✔️
      b) decrament steps ✔️
      c) if steps = 0 ✔️
        i) stop. Raycast again. If we still see the player, change the point we follow and go back to the beggining ✔️
  if they dont see the player:
    1) move around (patrol)
    2) stand still (idle)

Additional behaviors:
  1) Moving to cover
    a) if the enemies health is a bit low. Change the follow point to be behind cover and always move to it.
      i) once we get there stop and rest (slowly regen health)
  
  2) Using traps? (possibility)
    a) If the enemy sees a trap that it can use it will use it on the player
      i) (could be moving an explosive barrel to the player)
  
  3) Interaction with NPC (maybe)
    a) if enemy gets to npc first kill it.
