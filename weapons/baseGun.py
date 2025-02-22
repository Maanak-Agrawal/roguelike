from funcs import *
# what guns need:
# ability to create projectiles, aim at something, and draw itself
# requirements: position, entity to follow, position to shoot something at, angle to 'aim' (rotate) at, angle to shoot at

# other things: enchants, status effects, power modifications, speed modifications,

class BaseGun:
  def __init__(self, game, image, shootCD, gunManager, projectileManager, projectileImage, projectilePower, projectileSpeed, projectileCollision,):
    # all the stuff needed for projectiles
    self.projectileManager = projectileManager
    self.projectilePower = projectilePower
    self.projectileSpeed = projectileSpeed
    self.projectileImage = projectileImage
    self.projectileCollision = projectileCollision

    # used for getting images (rotated)
    self.baseImage = image
    self.manager = gunManager
    self.rotateAngle = 180 # defualts to 180, this can be converted to radians to get the angle to shoot stuff at.

    # used for shooting, and movement
    self.entity = None
    self.pos = [0, 0]
    self.shootCD = shootCD
    self.curShootCD = 0

    self.game = game

    self.targetPos = [0, 0]

  def copy(self,):
    return BaseGun(self.game, self.baseImage, self.shootCD, self.manager, self.projectileManager, self.projectileImage, self.projectilePower, self.projectileSpeed, self.projectileCollision)

  # this is called once (makes parameters a lot easier to look at.)
  def setEntity(self, entity):
    self.entity = entity
    self.pos = entity.pos.copy()

  def changeTargetPos(self, targetPos):
    targetPos = list(targetPos)
    self.targetPos = targetPos.copy()
    self.changeRotation()

  # the offset is how far the gun will be from the entity
  def update(self, targetPos=None, offset=10):
    if targetPos:
      self.changeTargetPos(targetPos)

    # we need to use our rotation angle to determine which side of the entity we will be on, if its < 180 then we should be on the right, > 180 left
    offset = offset if abs(self.rotateAngle) < 90 else -offset

    # move smoothly to our 'new' position (entities pos + offset)
    SMOOTHNESS = 4
    self.pos[0] += (self.entity.getRect().centerx - self.pos[0] + offset) / SMOOTHNESS
    self.pos[1] += (self.entity.pos[1] - self.pos[1]) / SMOOTHNESS

    # decrement shootCD if needed
    if self.curShootCD > 0:
      self.curShootCD -= 1

  def shoot(self, targetType):
    self.changeRotation()

    if self.curShootCD <= 0:
      self.curShootCD = self.shootCD
      img = self.getImage()
      self.projectileManager.addProjectile(degreeToRadian(self.rotateAngle), self.projectileSpeed, [self.pos[0] - img.get_width() // 2, self.pos[1] - img.get_height() // 2], self.projectileCollision, self.projectilePower, self.projectileImage, targetType)

  def changeRotation(self):
    a = radianToDegree(getAngle(self.pos, self.targetPos))
    if a != self.rotateAngle:
      # add code to set our rotate angle
      self.rotateAngle = a

  # will return a position with the scroll applied, when actually calling render, you dont apply scroll yet
  def getRenderPos(self, gameScroll):
    # we will render from the center of this
    img = self.getImage()
    pos = ((self.pos[0] - img.get_width() // 2) - gameScroll[0], (self.pos[1] - img.get_height() // 2) - gameScroll[1])
  
    return pos

  def getImage(self,):
    # get the image from manager
    return self.manager.getCachedSurf(self.baseImage , self.rotateAngle)

  def render(self,):
    img = self.getImage()
    self.game.renderNormalSprite(img, ((self.pos[0] - img.get_width() // 2), (self.pos[1] - img.get_height() // 2)))
