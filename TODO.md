✔️
❌

Base enemy ✔️ (mostly)

DONE:
  1) Gave enemies a 'targetEntity'.
    a) Allows finer control over enemy abilities (we can change there targets, so charm effects are very easy to do now.)
  
  2) Added a crosshair class and UI class.

  3) Removed Gunner Entity.
    a) Makes code much easier to read.

    BIG CHANGE. Guns are now directly passed into entities/anything using guns


1) refactor the base gun class. ✔️
  a) add crosshair to make it work ✔️
    i) requires a lot of other things to function, including UI
    ii) talk to tyler about what the ui should look like
      1. Hearts and sprites
      2. Bars (like rpg's)

2) Actually complete the enemy class (shooting, taking damage)
  a) approaches to handling damage ✔️
    i) give projectiles a list of 'targets' (could get hard to debug/read) ✔️
      1. projectiles check for collisions with the targets, then directly alter their health
    ii) give entities a list of projectiles that are trying to hit them (could get kind of annoying to control)
      1. entities check for collision with the projectiles, then alter their own health
    iii) have a specialized damage class that handles all damage types (helps control structure)
      1. Could handle all entities colliding with traps
      2. Can apply status effects and shaders
      3. could increase time complexity (O(n) -> O(n^2))
    iv) have the game class directly handle damage (hard to work with)
  WHAT I DID (for damage). So things that can apply damage will all have a designated manager (like projectileManger). The managers get passed all entities, and they handle damage.

  b) let enemies shoot after a certain amount of time ✔️ (i just call gun shoot, and they shoot once they can (based on cd), )
    i) Maybe have another gun class 'EnemyGun', inherits from baseGun and will shoot every so often.
      1. Code once - adjust parameters to make unique results.
      2. Easy to do

3) make loot system
  a) shop
  b) chest
  c) inventory
  d) save data

4) add traps to the procedural generation 

5) Optimize
  a) procede as needed.

5.5) IF NEEDED AFTER OPTIMIZING (this will take months)
  Switch rendering method. Pygame -> Modern gl.
  Relatively simple
  a) We already have the majority of the systems built including:
    i) system to render things (one at a time)
    ii) system to convert pygame -> texture
  b) and the rest we have the knowledge on how to do.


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
