✔️
❌

---------------------------------------------THOUGHTS FROM THIS COMMIT (WHILE CODING)-------------------------------------------------------------
So we are now implementing proper enemy placement in the procedural generation.
How do i want enemies to be placed (from a design prespective)?
^ nevermind, i was working on the animations (and fixing them). Im probably gonna actually add autoTiling in my next commit and then move onto proper enemy placement
autotiling is gonna be a PAIN

OK THIS IS A INCREDIBLY ANNOYING!
Identifying normal borders isnt too hard. - that was easy
Identifying corners is the bad part. Theres to many cases to account for when it comes to corners. Im able to find the sharp turn ones relatively easy, i need to figure out how to find internal (small) corners.

So internal corners have some criteria:

1) 2 perpendicular walls
  a) this isnt enough though, most borders fit into that criteria already.
    i. If we have (0, 0), (-1, 0), (1, 0), then (0, 0) technically has 2 perpendicular walls (-1, 0) and (1, 0).
  
  b) we could figure out some other way to say something is 'perpendicular'. we could look at (0, 0), and then look above it, and to the left/right. If it has a SINGLE tile on the x and y axis, then it is an internal corner. The issue with this is that its the EXACT same criteria for a sharp corner. So we need some other things too!

  c) Sharp corners have floor tiles bordering them... they have 2 tiles (one on each axis), and then they SHOULD have floor tiles NEAR it. Internal corners shouldnt. If we look at a tile, and it has 1 tile on each axis, and then NO floor tiles in the 4 cardinal directions, then we have an internal corner!

2) Differientiate internal and external.
  A) Internal - have exactly 1 tile on each axis. External - have exactly 1 WALL tile on each axis, and then they should have at LEAST 1 other tile on another direction (cardinal)

So that worked perfectly actually!
The issue now is that we have TOO many walls being made (and most of them are useless!). We have our wall border, which is working fine, but the we also have a bunch of wierd tiles inside that add a lot of thickness to the walls. I need a way to cull those walls. 

This isnt an issue that is arising within autotiling. Autotiling doesnt add any tiles. It just removes a few tiles (if they are useless), and then it also changes the way the tiles look (without editting their positions). The issue is coming from the algorithm being used to A) Identify walls and B) To make obstacles

Obstacles are being made in a clever but messy way. It works essentially the same way the procedural generation works (the base map generation at least). We find a free space within the map, then we have 4 goal points, and then send walkers through the points. Every position the walkers move over is deleted (the tile). This is clever because it creates good looking obstacles. Its messy because its relying on patterns within chaos.

The best way to fix the obstacle issue is relatively simple. The idea is to store all the positions that the walkers delete, then go through these positions, we should be able to identify 'gaps' in these positions. e.g. (0, 0), (2, 0). We can see (0, 0) -> (2, 0) is a 2 coordinate jump (so we gloss over (1, 0) and there may be a loose tile in the obstacle). If we go through the gaps and remove them from the dictionary then that SHOULD fix the issue im having.

The only hard part about this is determining which directions to 'look' in. Normally when looking for relationships with other tiles i can just use 4 cardinal directions, that wont work... I have to look towards the center only. If we have 4 points (0, 0), (25, 0), (0, 25), (25, 25), we cant go to (0, 0) and look towards (-100, 0), its outside of the obstacle so culling tiles there is horrible and will mess the algorithm up. We'd have to look at the position (0, 0), and then find the corner furthest away using distance formula. Wed find (25, 25). We should be able to find the difference between the points (wed get -25, -25), and then normalize and reverse the size (just make it -1, -1, and then 1, 1).

I guess thats kinda dumb though. We could just find the outline of the obstacle and then BFS through and cull all tiles?
Lets say we have outlines = (0, 0), (1, 0), (-1, 0), if we go to (0, 1), we should be able to see that we have a neighbor in the outlines list - (0, 0), so here we'd just replace (0, 0) - this would cause some unintended behavior with gentle corners though. Say we have (0, 0), (1, 0), (1, 1), (2, 1) - here we'd want to keep (1, 0) as a tile (and outline), because its gonna end up being a gentle corner. How do we identify that?

Im happy with it for now its not perfect by any means, but its good enough for now. I completely fixed it, i dont want to get burnt out (which is happening right now), so im going to move onto non-procedural generation stuff


old thinking:
  How can we effectively store and manage shaders (on the entity level)?
    So if we have an entity that should tint red for 30 frames, how would we A) store that the red tint ACTUALLY exists, and B) store that timer of 30 frames
    An easy way would just be to make 1 dictionary in the shader class that has all available shaders (tint colors, flash colors, grayscale, blur, etc...)
    That would work but then wed have to also have a cooldown dictionary in each entity, shaderCD = {} the keys would be the different shaders available and theyd lead to ints (0 for no cd 60 for 60 frame cd)
    In theory that works, but its A) Very bad memory wise. B) The worst code ive ever heard of.
  I THINK IM OVERTHINKING THIS. We can just have a class and call it 'entityShaderManager'. Entities will dispatch requests for shaders from this, and this will cache their shaded images, and this can also store how long they have what shaders for.

----------------------------------------------------WHAT IS ACCOMPLISHED THIS COMMIT---------------------------------------------------------
DONE:

1) Added wall tops to procedural generation - not working perfectly but getting burnt out so going to move on!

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
(done already, previous commit)

3.5.2) Autotiling - frustrated me so im moving onto something else

3.5.3) THIS IS ALSO GONNA HAPPEN IN THE MIDDLE OF LOOT! Fix enemies in the procedural generation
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
