✔️
❌

Base enemy ✔️ (mostly)

1) refactor the base gun class. ✔️
  a) add crosshair to make it work ✔️
    i) requires a lot of other things to function, including UI
    ii) talk to tyler about what the ui should look like
      1. Hearts and sprites
      2. Bars (like rpg's)
2) Actually complete the enemy class (shooting, taking damage)
  a) approaches to handling damage
    i) give projectiles a list of 'targets' (could get hard to debug/read)
      1. projectiles check for collisions with the targets, then directly alter their health
    ii) give entities a list of projectiles that are trying to hit them (could get kind of annoying to control)
      1. entities check for collision with the projectiles, then alter their own health
    iii) have a specialized damage class that handles all damage types (helps control structure)
      1. Could handle all entities colliding with traps
      2. Can apply status effects and shaders
      3. could increase time complexity (O(n) -> O(n^2))
    iv) have the game class directly handle damage (hard to work with)
3) make loot system
  a) shop
  b) chest
  c) inventory
  d) save data
4) optimize the whole game
  a) use pygame.fblit for particle rendering (maybe)
5) add traps to the procedural generation 


thinking:
How can we effectively store and manage shaders (on the entity level).
So if we have an entity that should tint red for 30 frames, how would we A) store that the red tint ACTUALLY exists, and B) store that timer of 30 frames
An easy way would just be to make 1 dictionary in the shader class that has all available shaders (tint colors, flash colors, grayscale, blur, etc...)
That would work but then wed have to also have a cooldown dictionary in each entity, shaderCD = {} the keys would be the different shaders available and theyd lead to ints (0 for no cd 60 for 60frame cd)

IF you dont know what to do, extend the enemies, with a SmartEnemy class (after completing the list up top)
Additional behaviors: (for smarter enemies)
  1) Moving to cover
    a) if the enemies health is a bit low. Change the follow point to be behind cover and always move to it.
      i) once we get there stop and rest (slowly regen health)
  
  2) Using traps? (possibility)
    a) If the enemy sees a trap that it can use it will use it on the player
      i) (could be moving an explosive barrel to the player)
  
  3) Interaction with NPC (maybe)
    a) if enemy gets to npc first kill it.
