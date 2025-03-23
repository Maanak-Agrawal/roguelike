✔️
❌

---------------------------------------------THOUGHTS FROM THIS COMMIT (WHILE CODING)-------------------------------------------------------------
Mostly everthing has been smooth so far - i've found a key issue with the system. Damage can happen from wherever. This isnt much of an issue currently (since there arent many sources of damage), but i need to streamline the whole system.
Having a damagableEntity along with a damageDealer class would be wise, the damagableEntity can store damageDealers and then apply them to itself. This has one main advantage - The entity actually knows whats damaging it.

Using this approach, another issue arises - What if we have one item, and it has 2 damage sources? Yes we could just dispatch the damages from 2 seperate damageDealers, but again, this will get hard to debug if this is occuring in hundreds of places. Having a class handle this would be wise - we can just throw multiple damage dealers in a list and sum up their damages

Implementing all of the damage systems has been relatively easy. I've ran into a major roadblock though - Effects.
Effects are a bit unique in the sense that they have their own unique effects they may apply. For example, an Ice effect may do 15 damage and apply a 50% slow.
The current system can easily handle the damage - Just throw it in a damageDealer and then have it apply damage, but the slow is a bit more complex (since we dont want to have the effect directly alter the entity). 
So what does the entity have to know in order to apply something? 1) The thing they are applying. 2) Where they are being 'applied' from (like the source, so bullet hit enemy, the source would be the Ice effect attached to the bullet). 3) How to apply it.

I'm being stubborn. So i have a question, why do i need the effect to be applied from within the entity. The answer to that is that i don't. All we need to know is where the damage is coming from.
Let's let the effect apply itself the same way it currently does. Boom, effect has been applied. We have effects inherit from damageDealer (if they do damage or not), if they do no damage we set damage to 0. BOOM, damage applied. Now lets talk about the source of damage, we have access to the source's type. BOOM, we know the source of damage! Now we have 2 things down, 1) Applying effect and damage. 2) Entity knows the source of the damage/effect.
Now we have 1 final component, in roguelikes, often their is some kind of reaction to status effects. Usually in the form of a shader, but for now, since i need to overhaul my rendering pipeline, im planning on using particles as a reaction. So we just throw some particles on and BOOM! 1) Applying damage/effect DONE! 2) Knowing source of effect/damage DONE! 3) Reaction DONE!

Ok i coded it up after like 2 hours.
So another issue came up with not giving the entity the effect. So i was updating the effects through the projectile, so if the projectile disappears, the effect disappears. This is really bad because i can hit an entity, then technically the effect is applied, but its not triggering at all. Its just their.

Im probably gonna just make a list in 'damagableEntities' and have it store effects that are being applied, this whole system as a whole is confusing enough. INSTEAD Of doing that, im just gonna mirror what i did for damage into effects.

So CompositeDamageDealer is gonna be removed, it sounds good on the outside because thats how the player thinks about it (when you think about it from a player's POV the bow gets enchanted with fire and then the BOW does fire damage and arrow damage at once, the bow doesnt create an effect and just apply that to the player).

So effectDealer - will store an effectType, and a duration. Functions -> ApplyEffect - takes in a modifier for the effect being applied (slow resistence or weakness) replaces get damage and will apply some effect (maybe a slow or charm)
Then DamagableEntity will do most of the hard work. It will store a list of effects, and then every frame, it will reset its attributes (doing self.speed = self.baseSpeed for example), and then it will tell all the effects to apply themselves onto the player.

old thinking:
  How can we effectively store and manage shaders (on the entity level)?
    So if we have an entity that should tint red for 30 frames, how would we A) store that the red tint ACTUALLY exists, and B) store that timer of 30 frames
    An easy way would just be to make 1 dictionary in the shader class that has all available shaders (tint colors, flash colors, grayscale, blur, etc...)
    That would work but then wed have to also have a cooldown dictionary in each entity, shaderCD = {} the keys would be the different shaders available and theyd lead to ints (0 for no cd 60 for 60 frame cd)
    In theory that works, but its A) Very bad memory wise. B) The worst code ive ever heard of.
  I THINK IM OVERTHINKING THIS. We can just have a class and call it 'entityShaderManager'. Entities will dispatch requests for shaders from this, and this will cache their shaded images, and this can also store how long they have what shaders for.

----------------------------------------------------WHAT IS ACCOMPLISHED THIS COMMIT---------------------------------------------------------
DONE:
1) Discovered and fixed glitch where movement under 1 in entities not being processed. Since pygame.Rects dont let sub-pixel movement occur (they dont support floats), and in collision we always set the entities position to be the rects position, we were technically never moving (even though the game THINKS we ARE moving). Fix was to only set position IF a collision ACTUALLY happens.

2) Slightly tweaked enemy placement in procedural generation.

3) Began reactoring damage (complete overhaul really). Damage will make a lot more sense now as it will be relatively 'centralized' (its gonna be handled through a few classes that share a few functions). 

4) Lots of art has been drawn (like 2 sprites or something but its a lot for me!), so spritesheet loading has been added.

5) Implemented new damage systems into damagableEntity. (players and enemies inherit form damagableEntity)

6) Refactored effects to fit in with new Damage Systems.

7) Added new effect system into damagableEntity.

8) Updated elementalItem to use the new effect system.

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


3.5.1?) THIS IS HAPPENING IN THE MIDDLE OF LOOT SYSTEMS! We are revamping how damage works ✔️

  We have added it into enemies and player, now integrate it into the effect systems.

3.5.2) THIS IS ALSO GONNA HAPPEN IN THE MIDDLE OF LOOT! Fix enemies in the procedural generation

  they r bad, make them spawn a bit further away from walls (they litterally only spawn next to walls and it frustrates me!)

3.5) loot system (refactored): TAKE BREAK FROM LOOT. FIND A BETTER WAY TO APPLY DAMAGE!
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

  b) Fix list comprehension (traversal specifically)
    i) Currently, when updating things like particles or enemies, we make a copy of the list and then iterate, this is very bad (memory wise), we can just go through in reverse order (which should help in theory)

  c) Optimize renderIndividualImage (in shader class) // this will need to happen no matter what.
    i) its very very innefficient (since we go through an entire pipeline, like 50 times if we have 50 enemies.)
      (im kinda annoyed that i overlooked that, its the worst code ever.)

  d) Make a quadTree or change how we store objects (like projectiles/enemies).
    i) quadtree would store the locations of everything in a tree structure (this will teach me a lot). This will be pretty hard to do, because when i think of a quad tree its confusing, the search ups would be O(log n) (which is pretty much the fastest you can get)
    ii) hashmap would essentially just store objects. So we do lists right now - enemies = [enemy1, enemy2]. It would change to be 
    enemies = {(65, 10): enemy1, (54, 28): enemy2}. This would be relatively easy to do since we just adjust hashmaps at the end of iterations.

    iii) Having a basic chunk system wouldnt be hard to create, but would help a lot. We basically just store objects in these chunks (along with wherever else they are already being stored. Now this will be horrible on memory but its gonna help a lot with collision_

  e) optimize tile rendering even more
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
