import funcs
from utils.animation import Animation

def add(assets, outerName, innerName, toAdd):
  if outerName not in assets:
    assets[outerName] = {}
  assets[outerName][innerName] = toAdd

def getAssets(spritesheet):
  # not being used yet. Been working on art and a spritesheet, this is here for prep on using my spritesheet.
  '''
  the spritesheet has 1 pixel markers within it.
  Green - new image
  blue - new sprite
  red - start animation
  yellow - start animation

  red followed by red will mean start animation,
    end animation, and then start a new one.
  '''
  '''
  ok. How it will work: 
  # basic structure:
  1) Find a green pixel.
  2) Go to the right until we find another green pixel.
  3) Cut out image (greenPixel1.y + 1 to greenPixel2.x - 1)

  # additional steps:

  # red pixel stuff:
  1) Look for red pixel, if we find one, note we are in an animation frame. 
    If we are already in an animation frame, then make that animation (using previously stored images.)
  2) Cut out images as usual BUT store it in a list

  # blue pixel stuff:
  1) If we see blue pixel then just incrament the current group (the key we add in the dictionary) to be + 1
    basically, go from OUTER_ORDER[0] -> OUTER_ORDER[1]

  # yellow pixel stuff.
  1) If we see yellow, make an animation using previously stored frames.

  -----GROUPED TOGETHER-------
  (pixel checks occur in this exact order.)
  a) Blue - incrament the outerOrderIndex being used. 
  b) yellow - create animation
  c) red - create animation (if needed), begin storing in a list (frames)
  d) Green - cut out image
  '''
  
  OUTER_ORDER = ['player', 'mage']
  INNER_ORDER = []
  # this is framedurations for the different animations in the game.
  # goes in order, so if idle animation comes first, that idle recieves a frame duration of the 1st index.
  # ^ same is true for the next few things.
  ANIM_FRAME_DURATIONS = [12, 5, 1, 23, 4, 1]
  ANIM_LOOP = [False, True, True, True, False]
  ANIM_PAUSE = [False, False, False, False, True]
  # the length of the following should be equal to the # of True values in the list immediately above.
  ANIM_PAUSE_FRAME = [1]
  ANIM_PAUSE_DUR = [20]

  WIDTH = spritesheet.get_width()
  # now the alg for loading the images:
  assets = {}

  outerIndex = 0
  innerIndex = 0
  animIndex = 0

  createAnimation = False
  inAnimation = False
  animationFrames = []
  prevGreen = None

  for x in range(WIDTH):
    if spritesheet.get_at(x + 1, 0) == 'blueColor': # blue color check
      outerIndex += 1

    if spritesheet.get_at(x, 1) == 'yellowColor': # yellow color check
      createAnimation = True
      inAnimation = False
    elif spritesheet.get_at(x, 1) == 'redColor': # red color check
      createAnimation = inAnimation
      inAnimation = True
    
    if createAnimation:
      if ANIM_PAUSE[animIndex]:
        animation = Animation(animationFrames, ANIM_FRAME_DURATIONS[animIndex], ANIM_LOOP[animIndex], ANIM_PAUSE[animIndex], ANIM_PAUSE_FRAME[animIndex], ANIM_PAUSE_DUR[animIndex])
      else:
        animation = Animation(animationFrames, ANIM_FRAME_DURATIONS[animIndex], ANIM_LOOP[animIndex], False)

      add(assets, OUTER_ORDER[outerIndex], INNER_ORDER[innerIndex], animation)
      innerIndex += 1
      animIndex += 1
      animationFrames.clear()

    if spritesheet.get_at(x, 0) == 'greenColor': # green color check
      if prevGreen:
        createImg = True
      else:
        prevGreen = (x, 0)


    if createImg:
      y = 1
      while spritesheet.get_at(x, y) != 'greenColor': # another green check, this is different though. (checking for the bottom pixels of green).
        y += 1
      size = (x - prevGreen[0] - 1, y)
      img = funcs.clipSurfaceFromSurface(spritesheet, (prevGreen[0] + 1, prevGreen[1]), size)
      if inAnimation:
        animationFrames.append(img)
      else:
        add(assets, OUTER_ORDER[outerIndex], INNER_ORDER[innerIndex], img)
        innerIndex += 1

      prevGreen = (x, 0)


