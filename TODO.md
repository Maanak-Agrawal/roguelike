✔️
❌

Base enemy ✔️ (mostly)

THINKING BOARD:
  1) Need to optimize enemy-projectile collision. More specifically, (less technically), how we 'update' enemies. We are updating them by renders (if not on screen, no update). A) That is bad. B) We need to be able to do something about apply damage. Iterating over all enemies for all damage cases is very high time complexity: For projectiles O(n*x) n is # enemies, x is number of projectiles. 
    Something that I have heard of a lot is called a quadtree. A quadtree is really not necessary for stuff like tile collision (O(1) is best), but for stuff like locating enemies near a projectile, it's king. Going through every enemy is O(n), using the quadtree is O(log n), we can just get close to the projectile in the tree and then check for collisions with those. Really, we could encapsulate every single thing that has collisions into the quadtree. But that is A) Unecceseary. B) Bad memory usage. I think that encapsulating general areas, and knowing the area we are looking for is fast enough.



DONE:
  1) made effective way to store enemy types (hashmap leading to enemies)
  2) added copy() function to enemy class (mostly so we can replicate enemy types multiple times over easily.)
  3) Discovered fatal issue with rendering pipeline. RenderIndividualImage is bad, yes it works, but its bad. Its very very very inefficient. In short, your going through a whole rendering pipeline (typically used to render hundreds of things at once), and then rendering one thing. renderIndividualImage has the right idea, the idea is amazing actually, but its not right. 2 routes to go here. 1) GPU rendering (2) IDK,research.
  4) Added enemies to procedural generation
  5) Layed foundation for game loop. Now we can run through a labyrinth and kill enemies. We need a loot system, and a system to go between labyrinths. Once thats figured out we r done with main game loop!


1) refactor the base gun class. ✔️
  a) add crosshair to make it work ✔️
    i) requires a lot of other things to function, including UI
    ii) talk to tyler about what the ui should look like
      1. Hearts and sprites
      2. Bars (like rpg's)

2) Actually complete the enemy class (shooting, taking damage) ✔️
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

2.5) Create enemy manager.✔️


3) make loot system
  a) shop
  b) chest
  c) inventory
  d) save data

4) add traps to the procedural generation 

5) Optimize
  a) Optimize renderIndividualImage (in shader class)
    b) its very very innefficient (since we go through an entire pipeline, like 50 times if we have 50 enemies.)
      (im kinda annoyed that i overlooked that, its the worst code ever.)


5.5) IF NEEDED AFTER OPTIMIZING (this will take months) (this will most likely be needed.)
  Switch rendering method. Pygame -> Modern gl.
  Relatively simple
  a) We already have the majority of the systems built including:
    i) system to render things (one at a time) (easily converted to rendering hundreds at a time with a MASSIVE dictionary for organization.)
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
