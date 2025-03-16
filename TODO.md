✔️
❌

---------------------------------------------THOUGHTS FROM THIS COMMIT (WHILE CODING)-------------------------------------------------------------
1) Most likely going to give all entities 'inventories'. The player will have the only complex one, but enemies will have simple lists of effects that they can apply. This is here so that we can have enemies apply effects easier (ice enemy applies slow, instead of making a whole class for that, we just give an enemy an ice effect). 

2) Damage needs a more clean and consise way to be applied. Again, considering making a simple damage class. All entities can have this class and it can maybe just handle hp as a whole. It could manage applying damage (to its own hp stat), adding hp to itself, and maybe even applying damage to other things. It'd operate more as a 'healthManager' than a pure damage manager.

3) 


old thinking:
  How can we effectively store and manage shaders (on the entity level)?
    So if we have an entity that should tint red for 30 frames, how would we A) store that the red tint ACTUALLY exists, and B) store that timer of 30 frames
    An easy way would just be to make 1 dictionary in the shader class that has all available shaders (tint colors, flash colors, grayscale, blur, etc...)
    That would work but then wed have to also have a cooldown dictionary in each entity, shaderCD = {} the keys would be the different shaders available and theyd lead to ints (0 for no cd 60 for 60 frame cd)
    In theory that works, but its A) Very bad memory wise. B) The worst code ive ever heard of.
  I THINK IM OVERTHINKING THIS. We can just have a class and call it 'entityShaderManager'. Entities will dispatch requests for shaders from this, and this will cache their shaded images, and this can also store how long they have what shaders for.

----------------------------------------------------WHAT IS ACCOMPLISHED THIS COMMIT---------------------------------------------------------
DONE:
1) Figured out how loot and inventory will work. Inventory has slots for passives, and then 1 active item. There will be no 'loot' class. Its all built into the item class. So items will have a function to apply themselves to something (in some way), and then a position in the world. If they are in the inventory they will work as loot, and once they enter the inventory they will work as items (actually applying themselves.)

2) Added obstacle creation into precedural gen (not the best but it can be tweaked to sharpen, it feels a lot better though). 

3) Added placing logic to items.

4) Added pickup logic to items. 

5) Threw the inventory into itemManager. This makes sense when you think about it, but it still may make MORE sense to put it directly into the player.

Sharpen up how loot will be stored (mostly the inventory), and then clean up the functions in items and inventories and stuff.

(was watching inpractical jokers so the code might not be the best, review it!)

-----------------------------------------------ACTUAL TODO LIST-----------------------------------------------------------------------------------
1) refactor the base gun class. ✔️
  a) add crosshair to make it work ✔️
    i) requires a lot of other things to function, including UI
    ii) talk to tyler about what the ui should look like
      1. Hearts and sprites
      2. Bars (like rpg's)

2) Actually complete the enemy class (shooting, taking damage) ✔️
  a) approaches to handling damage ✔️ (may need refactoring still.)
    i) give projectiles a list of 'targets' (could get hard to debug/read) ✔️ # needs to be changed probably.
      1. projectiles check for collisions with the targets, then directly alter their health
    ii) give entities a list of projectiles that are trying to hit them (could get kind of annoying to control)
      1. entities check for collision with the projectiles, then alter their own health
    iii) have a specialized damage class that handles all damage types (helps control structure)
      1. Could handle all entities colliding with traps
      2. Can apply status effects and shaders
      3. could increase time complexity (O(n) -> O(n^2))
    iv) have the game class directly handle damage (hard to work with)
  --------------look here-----------------------
  WHAT I DID (for damage). So things that can apply damage will all have a designated manager (like projectileManger). The managers get passed all 
  entities, and they handle damage.

  b) let enemies shoot after a certain amount of time ✔️ (i just call gun shoot, and they shoot once they can (based on cd))
    i) Maybe have another gun class 'EnemyGun', inherits from baseGun and will shoot every so often.
      1. Code once - adjust parameters to make unique results.
      2. Easy to do

2.5) Create enemy manager.✔️

3) make loot system (this changed completely. Look at 3.5)
  a) shop
  b) chest
  c) inventory

3.5) loot system (refactored):
  a) make item class.✔️
    i) needs inventory ✔️(makeshift)
  b) make elemental effects ✔️
    i) start by making the actual effects, then a wrapper for them (to combine their functionality with items.) ✔️
  c) Now make some sort of SpecialProjectile class and add elemental effects. ✔️ (added poison and fire.)

  d) loot class. (built into the item class)
    i) functionality to be picked up, added to inventory ✔️ (built into inventory)
    ii) create rarity system.

  e) make a loot manager class
    i) this will contain stuff like loot data
    ii) will basically manage all loot related things.
  
3.75) Maybe add delta time. Look at patato video on dt, he found a way to make it frame based instead of second based

3.9) Generalize everything.
  a) As ive been coding, ive been finding some inconsistencies (like massive inconsistencies). For example, projectiles and particles do timer -= 0.1 but stuff like effects do timer -= 1 (duration but u get the point). So im gonna have to go through and honestly make a sheet and write down everywhere that variables are modified using raw calculations (-=1 += 1 -= 0.1 += 0.1 stuff like that), and categorize them all. So particles doing timer -= 0.1 is visual effects, projectiles doing it is more-so efficiency/game design stuff.

3.999999999999999) (final step before optimizing.) Finish game-loop. This boutta be monumental! TYLER YOU BETTER BE HERE WITH ME WHEN WE DO THIS

4) Optimize
  a) Try compiling via Cython.
    i) this will automatically show ~1000x performance improvements.
    ii) If i spend some more time optimizing data types (e.g using ints instead of floats), then this will show crazy big improvements. I think i can hit 500 fps relatively easily if i spend a few months. Theres tons of Cython tutorials so those WILL help a lot.

  b) Optimize renderIndividualImage (in shader class) // this will need to happen no matter what.
    i) its very very innefficient (since we go through an entire pipeline, like 50 times if we have 50 enemies.)
      (im kinda annoyed that i overlooked that, its the worst code ever.)

  c) Make a quadTree or change how we store objects (like projectiles/enemies).
    i) quadtree would store the locations of everything in a tree structure (this will teach me a lot). This will be pretty hard to do, because when i think of a quad tree its confusing, the search ups would be O(log n) (which is pretty much the fastest you can get)
    ii) hashmap would essentially just store objects. So we do lists right now - enemies = [enemy1, enemy2]. It would change to be 
    enemies = {(65, 10): enemy1, (54, 28): enemy2}. This would be relatively easy to do since we just adjust hashmaps at the end of iterations.

  d) optimize tile rendering even more
    i) its as efficient as it can get (rendering wise, unless we use the GPU).
    ii) very memory inefficient though. We are caching so much, neighboring tiles from a position, and all the tiles on screen at a given offset.
        we are currently storing the tiles directly, instead of doing that, we can just cache the tiles positions (in the dictionary), then when we use the cache we can just do tile = self.tiles[key] instead of doing for tile in cache: <code using the cache>

4.5) IF NEEDED AFTER OPTIMIZING (this will take months) (this will most likely be needed.) (100% needed. This will be so helpful) (maybe not, compiling will help a lot.)
  Switch rendering method. Pygame -> Modern gl.
  Relatively simple
  a) We already have the majority of the systems built including:
    i) system to render things (one at a time) (easily converted to rendering hundreds at a time with a MASSIVE dictionary for organization.)
    ii) system to convert pygame -> texture
  b) and the rest we have the knowledge on how to do.

5) Save data


Smarter enemies ideas:
Additional behaviors: (for smarter enemies)
  1) Moving to cover
    a) if the enemies health is a bit low. Change the follow point to be behind cover and always move to it.
      i) once we get there stop and rest (slowly regen health)

  2) Using traps? (possibility)
    a) If the enemy sees a trap that it can use it will use it on the player
      i) (could be moving an explosive barrel to the player)
  
  3) Interaction with NPC (maybe)
    a) if enemy gets to npc first kill it.

trap ideas:
  spikes
