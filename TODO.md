✔️
❌

---------------------------------------------THOUGHTS FROM THIS COMMIT (WHILE CODING)--------------------------------------------------------------
1) Need to optimize enemy-projectile collision. More specifically, (less technically), how we 'update' enemies. We are updating them by renders (if not on screen, no update). A) That is bad. B) We need to be able to do something about apply damage. Iterating over all enemies for all damage cases is very high time complexity: For projectiles O(n*x) n is # enemies, x is number of projectiles. 
  (go check out optimizations dont read all this)
  Something that I have heard of a lot is called a quadtree. A quadtree is really not necessary for stuff like tile collision (O(1) is best), but for stuff like locating enemies near a projectile, it's king. Going through every enemy is O(n), using the quadtree is O(log n), we can just get close to the projectile in the tree and then check for collisions with those. Really, we could encapsulate every single thing that has collisions into the quadtree. But that is A) Unecceseary. B) Bad memory usage. I think that encapsulating general areas, and knowing the area we are looking for is fast enough. 

2) Loot and then how to apply damage via items:
  a) what does loot need? A) Rarity. B) Type. C) ID. D) Effect. E) Potentcy. F) CD. G) Synergies. H) Synergy effects.
    passive loot comes with conditions (sometimes).
    e.g. hit 3 times in a row before doing something.
    im wondering how youd code that, i guesss a class that handles that (maybe passiveItemCondition) (using the condition as a cd.)
    can do it kinda like i handle jumps, so store 1 var (curCondition) and another (goalCondition)
    then when calling applyEffect(), curCondition += 1 and if its goalCondition than we apply it.
    if it doesnt come with a condition, then it will just always trigger (like a 3 frame cooldown.)

    active loot usually comes with a cooldown, and then a input.
    sometimes though active loot has the player actively do something for the effect to trigger.

  b) right now im thinking purely of items (like gungeons passive and active items).
      im not thinking of stuff like companions or weapons. Those should probably have there own class.
      Im also not thinking of this correctly at all.
      loot shouldnt handle stuff at all really. Loot should have 2 things: 1 a location, 2 an item. The things im creating are items.
      baseLoot should really just handle 2 things. 1) being picked up. 2) being rendered.
  c) 1 main question, how would i apply effects? There are a few ways I could do it, I guess I could directly apply effects (so telling the item
      to apply some effect).
      or I could just do everything within player/enemy classes. I might want another class called DamageTakingEntity. This entity will recieve references to all sources of damage, and will apply damage as needed.
      this would help solve another problem (the projectile optimizations). If the entity isnt being updated/rendered, then it wont check for collisions.

old thinking:
  How can we effectively store and manage shaders (on the entity level)?
    So if we have an entity that should tint red for 30 frames, how would we A) store that the red tint ACTUALLY exists, and B) store that timer of 30 frames
    An easy way would just be to make 1 dictionary in the shader class that has all available shaders (tint colors, flash colors, grayscale, blur, etc...)
    That would work but then wed have to also have a cooldown dictionary in each entity, shaderCD = {} the keys would be the different shaders available and theyd lead to ints (0 for no cd 60 for 60 frame cd)
    In theory that works, but its A) Very bad memory wise. B) The worst code ive ever heard of.
  I THINK IM OVERTHINKING THIS. We can just have a class and call it 'entityShaderManager'. Entities will dispatch requests for shaders from this, and this will cache their shaded images, and this can also store how long they have what shaders for.

----------------------------------------------------WHAT IS ACCOMPLISHED THIS COMMIT---------------------------------------------------------
DONE:
  1) Discovered memory issue (1 gb after like 1 minute of running. Think its from the enemy system.) - wrong, its from surface caching in the tilemap system. The only reasonable way to solve it is the GPU, I hate how useful it is. The reason its impossible to fix is that the surface caching helps optimize a lot. Doing 200+ renders (each like 16x16) takes a lot longer than 1 surface thats the same dimensions as the screen. So caching a surface thats the size of the screen is expensive (memory wise). So the reason the GPU would fix it is that we wouldnt need to optimize via the surface. The gpu can do 200+ renders at once (using parallel processing), effectively accomplishing the same thing as the surface caching.

  2) Made various structures for loot.
    Made a wrapper for effects (to combine them with items).
    Made a small inventory system (gonna be re-made later).

  3) Made projectiles use data (the same way enemies use them.)

  4) Made a class where projectiles can have an effect (and apply them)

  5) Refactored the damaging logic for projectiles. Instead of having the manager directly alter health, we send a command to the projectile to apply damage. This is useful for effects and honestly is a lot easier to read. The only issue is having particles and crap. Something we could do is just add another attribute in the enemy classes and call it like 'prevHp', once that isnt == to hp then we know we got hit. This logic will be CRUCIAL for several different aspects in the future.

  6) Also changed basegun. SO now instead of sending in like 7 attributes for the projectile, we send it the manager and a type of projectile. The manager uses that projectile type when shooting.

-----------------------------------------------ACTUAL TODO LIST------------------------------------------------------------------------------------
1) refactor the base gun class. ✔️
  a) add crosshair to make it work ✔️
    i) requires a lot of other things to function, including UI
    ii) talk to tyler about what the ui should look like
      1. Hearts and sprites
      2. Bars (like rpg's)

2) Actually complete the enemy class (shooting, taking damage) ✔️
  a) approaches to handling damage ✔️
    i) give projectiles a list of 'targets' (could get hard to debug/read) ✔️ # needs to be changed probably.
      1. projectiles check for collisions with the targets, then directly alter their health
    ii) give entities a list of projectiles that are trying to hit them (could get kind of annoying to control)
      1. entities check for collision with the projectiles, then alter their own health
    iii) have a specialized damage class that handles all damage types (helps control structure)
      1. Could handle all entities colliding with traps
      2. Can apply status effects and shaders
      3. could increase time complexity (O(n) -> O(n^2))
    iv) have the game class directly handle damage (hard to work with)
  WHAT I DID (for damage). So things that can apply damage will all have a designated manager (like projectileManger). The managers get passed all entities, and they handle damage.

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

  d) loot class.
    i) functionality to be picked up, added to inventory
    ii) create rarity system.
    iii) make a loot manager class
      1. this will contain stuff like loot data
      2. will basically manage all loot related things.
  
3.75) Maybe add delta time. Look at patato video on dt, he found a way to make it frame based instead of second based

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
spikes.
