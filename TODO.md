✔️
❌

---------------------------------------------THOUGHTS FROM THIS COMMIT (WHILE CODING)-------------------------------------------------------------
Continuing where i left off: Considering a huge re-write and using completely event driven behavior.
So heres a quick flowhcart:

event occurs -> pack all necessary data into a dictionary along with keys that will act as variable names (these act as parameters) -> dispatch event to EventHandler -> eventHandler will dispatch these events directly through the source

Examples:
projectile hits enemy -> data [giver: 'projectile obj', 'reciever': enemy obj] -> give event handler: 'event = projCol, data = data' -> event handler will do: data.pop('reciever'), reciever.event(event, data).
player heals -> data[giver: 'item', 'reciever': player] -> give event handler: 'event = heal, data = 'data' -> pop reciever, and call reciever.event(event, data)

Pros - clean way to track all events, flows through a SINGLE source, but can be accessed anywhere. Accessing specific events will be easier (easier debugging later).
Cons - huge re-write, adds complexity, shows no result (but cleans code up?)

yea who cares im doing it!!

OK ive dont up to 5 on the done list (can kinda just turn my brain off for that part).
how item work with this system?
i think litterally trigger all handle() for items when player handles anything.
So that would work and wouldnt work at the same time?

so lets say we have an event called 'heal' and then an item that adds speed on heal.
How would the item add speed? Realistically, it wont just add speed for 1 frame, so its more of an effect.
Item - speed - function will add an effect that will constantly adjust the players speed every frame (for a set amount of time).
Event - heal

So player handle(heal) right? so then we'd go through and call handle() on all items. speed would see heal, and then apply the speed up on the player.
Lets say we have an item that makes the next bullet do extra damage when healing.
How would it happen? Well what do we need, 1) heal, 2) shoot.
So this is actually a dual event item! we have 2 event requirements for it to trigger, but they can happen on seperate frames.
We can actually solve this with something relatively simple, i think a boolean would work?
so heal - extraDamageNextShoot = true
shoot - if extraDamage - apply() else return False?

Then what if we have something else, lets say we have something that applies some effect when a projectile hits an entity

so this is much more complex. We have about 2 things happening. 1 we need to know when shooting. 2) we need to know when a projectile hits something, and 3 we need to apply it.

So maybe not horribly complex actually.
1 - shoot, we know when this happens in the player
2 - hit, hardest part, only 2 systems know when this happens (projectile and their manager).
3 - applying (built into item, just need to know what to apply to)

So my plan was to just send in additional effects. But that could be a possible issue, i was planning on sending effects or damages or whatever, and not actual items
It could be an issue if some item cant be encapsulated into an effect or damage, but im sure thats not a real issue since my systems are very flexible (those 2 in specific, can be indefinetly expanded via inheritance and polymorphism).

So the main issue here is how do we get the item's effect via handle()? I think maybe give items a flag 'toReact' and this is a string that will be an event.
For example, i shoot, player tells all items, handle('shoot'), so now the item will decide, if i need to react to shoot, and i can, then i will. If i cant react, then i will make toReact shoot.
Then, on the same frame, the player should shoot. When shooting, we can just go through, and trigger items that have 'toReact' equal to shoot?
How would an item know if it can react? so theres 2 main types again, passive active, and passive passive. Passive active will actively effect the world (adding anything that actively renders like another projectile). Passive passive will essentially just modify or add onto existing components (adding effects, giving speed, etc...)
Passive active can usually instant trigger (telling projectile manager to add projectiles or something). Passive passive wont. For example, adding an effect to a bullet that is shot, we have the flag to shoot, and then when we shoot, we just give the bullet our effect (in a list)

So what i could easily do is just have all items triggered by certain flags return a base damage dealer that does 0 damage for 1 frame or something, and then just have the list be created in one pass (no need for extra boolean flag 'toReact').
That does drastically decrease complexity, but has a tradeoff memory wise (barely any though, 0.01 kb for each thing i think). I think doing that would be simple, but at the same time, would putting that in 'handle' be wise?

^^ good ideas, use primed for items with multiple trigger conditions. Then if they are primed and another event occurs then they can fire!

So items that work with shooting specifically, they can just tell the projectile to add items to themselves directly. We can shoot, get the projectile (return projectiles from manager and then again in shoot), and then loop through items (pass projectile in) and let the items tell the projectile to add an item to them.

While impleemnting that, i realized i dont have a way to get returns through the event system (without having like 5 layers of returns). Im basically using a rip-off pointer (using a list) to return stuff (just setting a value in the list), which kinda sucks, im sure python (or Cython in the future) has some library to let me use a pointer.
Then i decided what to do. I can just have projItem, and then all items that are triggered by projectiles inherit there, and then they can just modify the effect in some way (need re-naming for ElementalEffectItem or whatever, its not really Elemental, its just EffectItem)

----------------------------------------------------WHAT IS ACCOMPLISHED THIS COMMIT---------------------------------------------------------
DONE:
1) Made element - base class that adds support for interaction with other world elements via events.
2) Made eventHandler - acts as a bridge between elements.
3) Adjusted projectile and related systems to use new behavior (also fixed random bug with player bullet collisions).
4) Tweaked gun class to use new systems and related behaviors (also cleaned up code a bit).
5) Fixed effects to work again (using new systems), also fixed a logic error (just found it).
6) Made a concrete way to apply items using inheritance.
7) Fixed small bug in animation not flipping when collisions are off.
8) Removed wierd try catches in managers (idk why i did that?).
9) Made a poison and fire passive item.
10) Fixed a random animation problem in the enemies (missing a .copy() in .copy() lol).

*NOTE* Considering changing from the current convoluted system of tracking events to just using an event handler (send in calls and parameters, then call function, and unpack parameters in function).
^ not really considering anymore... (thats kinda what this whole commit is)

AS I CODE, I WILL BE ON THE LOOK OUT FOR SECTIONS OF CODE THAT CAN BE TRANSITIONED INTO THE NEW EVENT SYSTEM! (i did do a full code read over to try finding mostly everything, but i mean tbf, i was sitting their reading code i already have internalized for like an hour straight, i wasnt paying ANY attention...)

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

3.5.4) HAPPENING IN THE MIDDLE OF LOOT! (loot related though). Re-write all code! (kinda not really), just use event driven behavior more.
  a) write EventSystem - polls events and dispatches said events
  b) write 'Element' - base class for everything, has a single function called 'onEvent', which will handle events.
    i) What can recieve events? entities (straight into physics), items, projectiles, text, inventory, animation?, weapons. And also, i think all classManagers.
      1. start slow, lets just add it into entities to start. Lets have only 1 event go through: command, which always prints.

  c) adjust all current code to utilize the new functionality.

THIS IS GONNA BE DIFFICULT, but it will be SO worth it.

3.5) loot system (refactored):
  a) make item class.✔️
    i) needs inventory ✔️
  b) make elemental effects ✔️
    i) start by making the actual effects, then a wrapper for them (to combine their functionality with items.) ✔️
  c) Now make some sort of SpecialProjectile class and add elemental effects. ✔️ (added poison and fire.)

  d) loot class. (built into the item class)
    i) functionality to be picked up, added to inventory ✔️ (built into inventory)
    ii) create rarity system.

  e) make a loot manager class
    i) this will contain stuff like loot data
    ii) will basically manage all loot related things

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
    i) its very very innefficient (since we go through an entire pipeline, e.g. 50 times if we have 50 enemies.)
      (im kinda annoyed that i overlooked that, its the worst code ever.)

  d) Make a quadTree or change how we store objects (like projectiles/enemies).
    i) quadtree would store the locations of everything in a tree structure (this will teach me a lot). This will be pretty hard to do, because when i think of a quad tree its confusing, the search ups would be O(log n) (which is pretty much the fastest you can get)
    ii) hashmap would essentially just store objects. So we do lists right now - enemies = [enemy1, enemy2]. It would change to be 
    enemies = {(65, 10): enemy1, (54, 28): enemy2}. This would be relatively easy to do since we just adjust hashmaps at the end of iterations. Raises memory usage a LOT though (maybe like tripling or even quadrupling it)

    iii) Having a basic chunk system wouldnt be hard to create, but would help a lot. We basically just store objects in these chunks (along with wherever else they are already being stored. Now this will be horrible on memory but its gonna help a lot with collisions). Another issue is that things can move in between chunks, but at the end of movement cycles we can just convert positions to chunk position and move to that chunk if we arent already in it (kinda like the hashmap but better?)

  e) optimize tile rendering even more
    i) its as efficient as it can get (rendering wise, unless we use the GPU).
    ii) very memory inefficient though. We are caching so much, neighboring tiles from a position, and all the tiles on screen at a given offset.
        we are currently storing the tiles directly, instead of doing that, we can just cache the tiles positions (in the dictionary), then when we use the cache we can just do tile = self.tiles[key] instead of doing for tile in : 'code using the cache'

4.5) IF NEEDED AFTER OPTIMIZING (this will take months) (this will most likely be needed.) (100% needed. This will be so helpful) (maybe not, compiling will help a lot.)
  Switch rendering method. Pygame -> Modern gl.
  Relatively simple
  a) We already have the majority of the systems built including:
    i) system to render things (one at a time) (easily converted to rendering hundreds at a time with a MASSIVE dictionary for organization.)
    ii) system to convert pygame -> texture
  b) and the rest we have the knowledge on how to do. cache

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
