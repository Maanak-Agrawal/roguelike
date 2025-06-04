from funcs import *
from misc.element import Element
# what guns need:
# ability to create projectiles, aim at something, and draw itself
# requirements: position, entity to follow, position to shoot something at, angle to 'aim' (rotate) at, angle to shoot at

# other things: enchants, status effects, power modifications, speed modifications,

class BaseGun(Element):
  def __init__(self, eventHandler, game, image, shootCD, gunManager, projectileManager, projectileType):
    super().__init__(eventHandler)
    # all the stuff needed for projectiles
    self.projectileManager = projectileManager
    self.projectileType = projectileType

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
    return BaseGun(self.eventHandler, self.game, self.baseImage, self.shootCD, self.manager, self.projectileManager, self.projectileType,)

  # this is called once (makes parameters a lot easier to look at.)
  def setEntity(self, entity):
    self.entity = entity
    self.pos = entity.pos.copy()

  def handle(self, event, data):
    if (event == 'shoot'):
      if ('return' in data):
        data['return'][0] = self.shoot(data['type'], ret=True)
      else:
        self.shoot(data['type'], ret=False)

  def changeTargetPos(self, targetPos):
    targetPos = list(targetPos)
    self.targetPos = targetPos.copy()

  # the offset is how far the gun will be from the entity
  def update(self, targetPos=None, offset=10):
    if targetPos:
      self.changeTargetPos(targetPos)
      self.changeRotation()

    # we need to use our rotation angle to determine which side of the entity we will be on, if its < 180 then we should be on the right, > 180 left
    offset = offset if abs(self.rotateAngle) < 90 else -offset

    # move smoothly to our 'new' position (entities pos + offset)
    SMOOTHNESS = 4
    self.pos[0] += (self.entity.getRect().centerx - self.pos[0] + offset) / SMOOTHNESS
    self.pos[1] += (self.entity.pos[1] - self.pos[1]) / SMOOTHNESS

    # decrement shootCD if needed
    if self.curShootCD > 0:
      self.curShootCD -= 1

  def shoot(self, targetType, ret):
    if self.curShootCD <= 0:
      self.curShootCD = self.shootCD
      returnData = [None]
      self.eventHandler.dispatch('add', data={'sender': self, 'reciever': self.projectileManager, 'return': returnData, 'angle': degreeToRadian(self.rotateAngle), 'pos': self.getPos(), 'targetType': targetType, 'type': self.projectileType})

      if (ret): 
        return returnData[0]

  def changeRotation(self):
    a = radianToDegree(getAngle(self.pos, self.targetPos))
    if a != self.rotateAngle:
      self.rotateAngle = a

  def getPos(self,):
    img = self.manager.getCachedSurf(self.baseImage , self.rotateAngle)
    return [self.pos[0] - img.get_width() // 2, self.pos[1] - img.get_height() // 2]

  def render(self,):
    img = self.manager.getCachedSurf(self.baseImage , self.rotateAngle)
    self.game.renderNormal(img, self.getPos())
