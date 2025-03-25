✔️
❌

---------------------------------------------THOUGHTS FROM THIS COMMIT (WHILE CODING)-------------------------------------------------------------
So we are now implementing proper enemy placement in the procedural generation.
How do i want enemies to be placed (from a design prespective)?
^ nevermind, i was working on the animations (and fixing them). Im probably gonna actually add autoTiling in my next commit and then move onto proper enemy placement

old thinking:
  How can we effectively store and manage shaders (on the entity level)?
    So if we have an entity that should tint red for 30 frames, how would we A) store that the red tint ACTUALLY exists, and B) store that timer of 30 frames
    An easy way would just be to make 1 dictionary in the shader class that has all available shaders (tint colors, flash colors, grayscale, blur, etc...)
    That would work but then wed have to also have a cooldown dictionary in each entity, shaderCD = {} the keys would be the different shaders available and theyd lead to ints (0 for no cd 60 for 60 frame cd)
    In theory that works, but its A) Very bad memory wise. B) The worst code ive ever heard of.
  I THINK IM OVERTHINKING THIS. We can just have a class and call it 'entityShaderManager'. Entities will dispatch requests for shaders from this, and this will cache their shaded images, and this can also store how long they have what shaders for.

----------------------------------------------------WHAT IS ACCOMPLISHED THIS COMMIT---------------------------------------------------------
DONE:
1) Got spriteSheetLoader working! (its broken)

2) Implemented animation! EVERYTHING BROKE!!!! (fun!)

3) Removed renderShadedSprite for 2 main reasons. 1) its extremely inefficient. 2) It doesnt let colorkeys happen properly, and it also flips everything for some reason. I didnt notice this since the old sprites were the same upside down as they were right side up.

4) Fixed spriteSheetLoader

5) Added animation changing logic into player.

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
  Damage basically has a class now (DamageDealer), and then damagableEntity can take a damageDealer and then it can basically apply that damage to itself.
  We have added it into enemies and player, now integrate it into the effect systems.

adding the spritsheet and animations broke everything... FIX EVERYTHING!
List of broken stuff:
  1) Collision - its like 10 rn (going to bed in a few minutes) The fix to this is adjusting the size variable in the constructurs. The old sprites had sizes of 4, 14. Now the sizes have changed. Get the average width and heights from the sprites and store it. I'd write it down somewhere in this file to store it for later use (on the mage whenever its actually being used as an enemy).
  2) Particle rendering - i think we need to render by the actual position instead of the center position now.   
  3) The actual animations are broken (spritesheet loader is messed up somewhere) - idk (this is the main issue, debug the spritesheetLoader)-remove first blue pixel (and let index start at 0). order is completely messed up. I think have blue happen at the end instead of the beginning.
  4) Self.flip not being set properly (only noticed now). - probably an incorrect == sign instead of >=/<= FIXED!
  5) Particle and projectile collision broken - something about rendering from center and the angleMovement class is probably messed up.

  SPRITESHEET FIXES - so i think that one, we hit blue too early. An example is the transition from 'player' 'hit' to 'mage' 'run'.
  I think i hit that green red blue pixel, i see the red, i make an animation (before adding the last frame of 'hit'), and then i see the blue, so i go from 'player' to 'mage' and then i see green so i finally add it into the animation frames, and then i continue on and do the rest of 'mage' 'run' (probably ignoring the last frame again). Im sure this is happening with 'player' 'idle' -> 'player' 'run' and i just cant notice it.
  So i think the fix to what i just described is just tweaking the order around. Maybe we can check for green pixels and add the image first, and then we can check if we see the other colors (i dont think the order for the other colors matters much). This should fix it since now we will - See green, check if we need to add an image, add an image, and then we can check for yellow and red, create an animation if we need to then, and then finally do blue pixel checks at the end.
  Lets run through a test (just the player idle -> player run). 1) We see a green pixel. Now prevGreen is something - no creating an image yet though. 2) We see the red pixel - now we know we are in an animation and that we need to add images to a list. 3) We see a blue pixel, so we incrament - THIS IS WRONG! (i think i just remove the first blue pixel in the spritesheet). 4) We do our next green create an an image, store it in the list. THIS REPEATS LIKE 3 TIMES UNTIL WE SEE THE FIRST 'run' FRAME. 5) We see the pixels just before 'run'. We see green. So we store the last frame of 'idle'. 6) We see red, now we know to create an animation (and that we are in an animation still) - create the animation and add it. 7) We continue onto the 'run' animation.


3.5.2) THIS IS ALSO GONNA HAPPEN IN THE MIDDLE OF LOOT! Fix enemies in the procedural generation
  they r bad, make them spawn a bit further away from walls (they litterally only spawn next to walls and it frustrates me!)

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

6) Polish

  a) Death effects to enemies. 
    i) We can tint red (make a red surf with alpha and then blend via RGBA_ADD when blitting, and then blit that onto the display)
    ii) We can shoot particles made up of the image's color (get color by using Pygame.Surface.get_at()), this isnt too efficient though.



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
