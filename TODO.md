✔️
❌

---------------------------------------------THOUGHTS FROM THIS COMMIT (WHILE CODING)-------------------------------------------------------------

- throw inventory into player ✔️
- add visual aspect to inventory -> probably going to actually just have a 3rd display and call it 'ui', and have all ui elements draw to that (and display that over the normal display)✔️
- incorporate text with game more -> display text over the items -> probably make a 'font' class that supports subtle animation, like a floaty one (moving up and then down slowly) -> maybe mess with besier curves and animating those ✔️
  IM DOING BEZIER CURVES CAUSE THEY SEEM LIKE FUN TO MESS AROUND WITH!!!!
  So the idea is that you make a bezier curve using some fancy math functions, then you use it to calculate positions.
  You can basically visualize the y axis as a 'change in y' meaning how much the y position will change AT THAT x position (so y = 20 means +20 y, so once the y position at a given x on a curve = 20, the y position must change by 20).
  This means we can make a curve, and then just link it up to a position
Bezier curves made! (in testing)

Right now everything is kinda a jumbled mess - what do i mean? Well, 1) ShadedRender -> not used. 2) Normal Render. 3) UiRender? (possible). 4) fBlits. 5) renderRect? (possible)
All 5 of these are needed, but at the same time not organized in a comprehensive way.
1) -> remove functions/features not being used, AKA shadedRender
2) -> clean up normal render (if possible)
3) -> UiRender should have its own display to blit on, that is displayed over the game. This will not factor in the games scroll. (MAYBE screenshake, but not plausible)
4) -> fblits can be further improved by added a 'ui' flag, if set to true then simply change the display being rendered on.
5) -> renderRect should have a flag for ui, if false then apply the scroll directly onto the rect, and then render onto the game screen. if set to true then dont scale and render onto the ui.

Finally, at the end, just blit the ui over the display onto the screen (then push onto the gpu and stuff).
This will be revised further when transfering from cpu renders to gpu renders.

OK DONE!!
So shadedRender removed, normal render has a ui flag to blit onto the appropriate surface along with outline support, fblit has similar features, and rect has similar features as well.

Got active item being drawn onto screen along with a little opaque border

Ok so now im working on bessier curves + font!
So bezier curves r easy - take 4 points and boom done we can output the value at the curve. Input a smoothly changing value and done!

Font is very wierd
All reasons font would be displayed
  a) description (for an item maybe?)
  b) dialogue (npc to player?)
  c) titles (title screen, boss titles etc...)
  d) names (item name, boss name etc...)
So how do we know to display these?
description -> item is easy, if it can be picked up display its description, same with when its in the inventory. If its being hovered over, we can just display the description.
dialogue -> gets a queue (some input) from the player to begin. The text is displayed, and then we wait for an output, then we go on to the next thing. Only wait for a second input if the player is in a certain distance (after the initial output)
titles -> can vary in complexity. For bosses i think its simple enough, when in boss rooms just display a title (simple check). if we r on title screen display the title etc. (i think at least, titles should be fairly simple)
names -> relatively easy? item name -> display if it can be picked up (same as descitptions), boss -> same as title, npc -> if interacting with player.

So with this. I can distinguish the things a text class may need.

1) Text itself (string)
2) Position to display.
3) intro (bool) -> signals if we are in the initial animation phase
4) outro (bool) -> signals if we are in exiting animation phase
5) bessier (BessierCurve) -> the bessier curve used by the text
6) renderer (Font) -> font manager used to render text
7) exit (void) -> just eases out and fades using a bessier curve.
8) intro (void) -> just eases in and fades in using a bessier curve
9) render (void) -> just tells the font manager to render it (if needed)

So how do we let the text know its appearing or disappearing onto screen? (this is the hard part and why i broke it down earlier)
2 routes here
  1) Have everything manage its own text. So bosses would render their name + title, npc's would render what they say, etc.
    pros - everything handled at a local scale (similar to many other systmes like damage in the sense that damage is applied and handled at the same location), easy to debug (since errors can quickly be localized down to a single class/function)
  2) Let an external system handle EVERYTHING. so essentially just a bunch of if statements in a single function dispatching requests.

Yea im letting everything manage its own text, thats a HUGE re-write (if you can even call it that, its more just adding code). Im just gonna implement the text, and get it working. Once thats done, ill commit and then next commit will be tweaking current systems to support text (it wont be huge tweaks, just small tweaks here and there.)
So how will they know if text is appearing/disappearing.
So lets run it down for the more complex things
  a) items - so intro is easy, if can be picked up then initiate intro into the text. Then outro is the harder part, if we could be picked up last frame, but not this frame, then we should outro? is this extendable though? yes i think, if i build it into a base class somewhere
  b) npc's - intro is easy, the first time they speak have an intro happen. and then when its talking, we just change the 'text' attribute in the text object. Then once they cant speak, outro occurs and text stops rendering afterwards.


  c) So im maybe dumb? In theory, we just need an intro sequence. Once the entity/text render called stops telling text to render, we can confidently say its in the outro phase. So we can just store 1 frame back 'renderedLast' if renderedLast is true, and we arent rendering here. Then trigger the outro, and let it finish and stop renders. So that leaves a question, do we always update text no matter what? and then inside text we can check if we actually need to update (check intro, bessier f, and outro status)


So i got text working, the curve 'works' but if i look at dafluffypatatoes, mine looks VERY bad compared to his.
I think he might have an item class, and then he may just link its position to a text object, and then that text object just adjusts itself as needed.

So maybe i just need to make specialized text classes for each type of text needed?
so - itemText -> would have text, a bezier, font, and renderedLastFrame. Instead of having 'pos', we would just have 'item'.
Then inside of update, we can just link their positions and just render when needed.

Lets map out what everything would look like (in theory):

itemText - text, bezier, font, itme, renderedLastFrame. Renders using the items position and a small offset.
nameText - text, font, bezier (most likely gonna be a null Bezier that acts as a position since having animated names could be messy).
titleText - text, bezier, font, pos (dont think linking is 100% necessary here)
dialogueText - text, bezier, font, pos, (can just change text repeatedly).

So really, dialogue, name, and titles dont need anything special (in theory). Im thinking im being dumb, my architecture isnt the issue. Im comparing my prototype to his finished project, which is dumb. Let me add some more polish to see how text will work.

Maybe what i really need is a 'pointerText' this will have a line that points to a detail? Or maybe just better bezier curves? The issue is that i lose a lot of detail. The movement just doesnt look smooth and continous (as it should), it looks jittery and jumps at least 1 pixel at a time (which feels wrong)

Bezier curves wont work.
I think im just gonna store a position for each character individually, and then when rendering i just use each characters individual position?
Or to simplify, i can just store a y pos for each character (and use the x pos of the text itself)

old thinking:
  How can we effectively store and manage shaders (on the entity level)?
    So if we have an entity that should tint red for 30 frames, how would we A) store that the red tint ACTUALLY exists, and B) store that timer of 30 frames
    An easy way would just be to make 1 dictionary in the shader class that has all available shaders (tint colors, flash colors, grayscale, blur, etc...)
    That would work but then wed have to also have a cooldown dictionary in each entity, shaderCD = {} the keys would be the different shaders available and theyd lead to ints (0 for no cd 60 for 60 frame cd)
    In theory that works, but its A) Very bad memory wise. B) The worst code ive ever heard of.
  I THINK IM OVERTHINKING THIS. We can just have a class and call it 'entityShaderManager'. Entities will dispatch requests for shaders from this, and this will cache their shaded images, and this can also store how long they have what shaders for.

Taking a shot at actually making a passive
so im gonna delete 'effectProjectile' and just give projectile a list called 'additionalEffects' and then i can just supply anything i need into that list (and can be modified via projectileManager.addProjectile)
Also requires very minor tweaks to items. Maybe just make a big dictionary called 'triggerConditions' and just have it be true or false, so i can have 'Projectile' and then true if it triggers when a projectile hits something. I could also just do this with subclasses but thats kinda overkill and adds unnecessary hierarchy.
Small thinking really quick. Hashmaps arent good for memory (list of linked list = bad but fast). Maybe having a single function called 'does trigger' or something in each item class, and going for a more heirarchal approach is better?
So we could have: ProjectileBasedItem() and then when we shoot, we can just do for items in items: if (item.triggeredBy(projectile)): shoot...
I guess at the same time thats useless? Im still gonna need to check what the condition is?

ISINSTANCE I CAN USE isInstance!!!! So projectile items REQUIRE a projectile right? Also deaths? how would the player even know that something died? it really has no idea, the system overall knows that something is dead, but the player itself doesnt. I think we just need a function called 'onEvent' in player, which will trigger every item thats triggered by an item.

I didnt wanna do triggerMap because of memory consumption, and also more complex events. I guess all complex events (i was thinking on x kill do y), can be broken down into smaller events (we can do self.deaths = 0, onDeath, self.deaths += 1, if (self.deaths % x): do (y)). Trigger map looks better now.

Lets have a quick list of items and events they're triggered by:

fire bullets - triggered by shooting any projectile
explosive bullets - triggered by shooting any projectile and a random chance.
heal - triggered by death and a random chance
speed - triggered by heal

shield - triggered by direct input from the player

Lets see how wed map these out.
fire bullets - we shoot in player. We can go through and check if an item is triggered from shooting, if it is, then we add it to additional effects.
Explosive bullets - ^ and also we add a random.random() in there
heal - projectileManager calls onEvent('enemyDeath') in player. Player will then iterate through and check for items being triggered by that, if it is then activate it?
speed - onEvent('heal') would be triggered every time the player heals. This would just grant some quick speed
shield - onEvent('activeItem') triggers active?

Now that i think about it, what im building is litterally an event handler. This is a fairly complex system and is a core part of game engines! (im getting good at this whole coding thing!!!)

IM SO DUMB. LISTS. LISTS ARE THE SOLUTION. NOT HASHMAPS.
So look:
onEvent():
  for item in item:
    if item.triggeredBy(event):
      |trigger effect|

triggeredBy(event):
  return event in self.triggers:

Also making me wonder, this is what i called 'inventory update' right? So im wondering, what is the point of inventory update at this point? im basically designing it rn? I guess it would just decrament stuff like cooldown? In reality, my plan was to have the items somehow check for stuff like shooting or healing whatever their trigger condition is, but id have to supply so much stuff over to the item manager or the item (somehow) that im not sure that idea is even worth it? In reality, i could easily make a function or 2 in all condition places to check for effects but still, its something id rather not do.

----------------------------------------------------WHAT IS ACCOMPLISHED THIS COMMIT---------------------------------------------------------
DONE:
1) Removed shadedRender from game class.
2) Made a uiDisplay that will use the screen's native resolution.
3) Added support for the new display's rendering into the current render methods (in game)
4) Gave some more reaction to getting hit via screen shake.
5) Reworked how items have their positions moved/assigned to use a function.
6) Made text class and gave it animation.
7) Added text into item and just made it work (not particulury polished or anything yet, maybe next commit?).
8) Slightly reworked projectiles. Added a list so we can add additional effects/damages to projectiles (also replaces EffectProjectile, so thats removed).

*NOTE* Considering changing from the current convoluted system of tracking events to just using an event handler (send in calls and parameters, then call function, and unpack parameters in function).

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
