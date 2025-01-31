✔️
❌

Base enemy ✔️ (mostly)

1) refactor the base gun class.
  a) add crosshair to make it work
    i) requires a lot of other things to function, including UI
    ii) talk to tyler about what the ui should look like
      1. Hearts and sprites
      2. Bars (like rpg's)
2) optimize the whole game
  a) use pygame.fblit for particle rendering
3) add traps to the procedural generation


thinking:
crosshair needs to be stored in global (game) space, not in screen space
we can render using the same formulas (game space - scroll)
we can just get the mouse position, this is the goal position (of the formula above), so we can inverse the formula and get game space
so game space = mouse pos + scroll (in theory)


IF you dont know what to do, extend the enemies, with a SmartEnemy class
Additional behaviors: (for smarter enemies)
  1) Moving to cover
    a) if the enemies health is a bit low. Change the follow point to be behind cover and always move to it.
      i) once we get there stop and rest (slowly regen health)
  
  2) Using traps? (possibility)
    a) If the enemy sees a trap that it can use it will use it on the player
      i) (could be moving an explosive barrel to the player)
  
  3) Interaction with NPC (maybe)
    a) if enemy gets to npc first kill it.
