import funcs
from utils.animation import Animation

def add(assets, outerName, innerName, toAdd):
  if outerName not in assets:
    assets[outerName] = {}
  assets[outerName][innerName] = toAdd

def getAssets(spritesheet):
  SPRITESHEET_WIDTH = spritesheet.get_width()

  GREEN_PIXEL_COLOR = (106, 190, 48)

  OUTER_ORDER = ['player', 'mage', 'sharpTurnWallTop', 'blank', 'smallTurnWallTop', 'wall', 'wallTop', 'groundTile', 'skeleton', 'gun', 'redBullet']
  INNER_ORDER = ['idle', 'run', 'hit', 'run', 'topRight', 'topLeft', 'bottomRight', 'bottomLeft', 'blank', 'topRight', 'topLeft', 'bottomRight', 'bottomLeft', 'wall', 'right', 'left', 'top', 'bottom', 'cross', 'cracked', 'base', 'idle', 'run', 'pistol', 'small', 'medium', 'big']
  # this is framedurations for the different animations in the game.  'topRight' 'topLeft' 'bottomRight' 'bottomLeft'
  # goes in order, so if idle animation comes first, that idle recieves a frame duration of the 1st index.
  # ^ same is true for the next few things.
  ANIM_FRAME_DURATIONS = [12, 8, 5, 24, 12, 8] 
  ANIM_LOOP = [True, True, False, True, True, True]
  ANIM_PAUSE = [False, False, False, False, False, False]
  ANIM_PAUSE_FRAME = []
  ANIM_PAUSE_DUR = []
  assets = {}

  outerIndex = 0
  innerIndex = 0
  animIndex = 0

  createImg = False
  createAnimation = False
  inAnimation = False
  animationFrames = []
  prevGreen = None

  x = 0
  while (x < SPRITESHEET_WIDTH):
    if spritesheet.get_at((x, 0)) == GREEN_PIXEL_COLOR:
      if prevGreen:
        createImg = True
      else:
        prevGreen = x
    
    # so now process images
    if createImg:
      createImg = False # we are creating now

      # get the size.
      y = 1
      while (spritesheet.get_at((x, y))) != GREEN_PIXEL_COLOR:
        y += 1

      size = (x - prevGreen - 1,  y)
      image = funcs.clipSurfaceFromSurface(spritesheet, (prevGreen + 1, 1), size)
      # now process it as needed:
      if inAnimation:
        animationFrames.append(image)
      else:
        # we add it into assets directly and then incrament all the indexes.
        add(assets, OUTER_ORDER[outerIndex], INNER_ORDER[innerIndex], image)
        innerIndex += 1

      prevGreen = x
    
    # now process all the animation stuff
    if spritesheet.get_at((x, 1)) == (251, 242, 54): # yellow color
      inAnimation = False
      createAnimation = True
    elif spritesheet.get_at((x, 1)) == (172, 50, 50): # red color
      createAnimation = inAnimation
      inAnimation = True
    
    # make animation if necessary:
    if createAnimation:
      createAnimation = False
      if ANIM_PAUSE[animIndex]:
        # make an animation and add it to assets.
        animation = Animation(animationFrames.copy(), ANIM_FRAME_DURATIONS[animIndex], ANIM_LOOP[animIndex], True, ANIM_PAUSE_FRAME[animIndex], ANIM_PAUSE_DUR[animIndex])
      else:
        animation = Animation(animationFrames.copy(), ANIM_FRAME_DURATIONS[animIndex], ANIM_LOOP[animIndex], False)


      # now add the animation.
      add(assets, OUTER_ORDER[outerIndex], INNER_ORDER[innerIndex], animation)
      animationFrames.clear() # we have used the frames up now (thrown them in an animation).

      # ok since we've added it into the list, we can now incrament our index.
      innerIndex += 1
      animIndex += 1
    
    # now process blue pixels:
    if x != SPRITESHEET_WIDTH - 1:
      if spritesheet.get_at((x + 1, 0)) == (95, 205, 228):  # blue color
        outerIndex += 1

    x += 1
  return assets