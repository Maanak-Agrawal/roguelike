from movementHandlers.angleMovement import AngleMovement
from funcs import *

class Projectile(AngleMovement):
  # make sure to actually pass in the manager and an image.
  def __init__(self, game, angle, pos, speed, collision=False, power=1, manager=None, image=None, timer=50, type='Normal', piercing = 1):
    super().__init__(game, angle, pos, speed, collision)
    self.power = power
    self.piercing = piercing
    self.image = image
    self.manager = manager
    self.timer = timer
    self.type = type

  def copy(self,):
    return Projectile(self.game, self.angle, self.pos.copy(), self.speed, self.collision, self.power, self.manager, self.image, self.timer, self.type, self.piercing)


  def getRenderPos(self):
    surf = self.manager.getCachedSurface(self.image, radianToDegree(self.angle))
    return (int(self.pos[0] + surf.get_width() // 2), int(self.pos[1] + surf.get_height() // 2))

  # hit as in like hit an entity (if that makes sense)
  def hit(self, entity):
    entity.hp -= self.power

  def update(self, tilemap, ):
    self.timer -= 0.1
    return super().update(tilemap, ) or self.timer <= 0

  def getSurface(self,):
    return self.manager.getCachedSurface(self.image, radianToDegree(self.angle))

  # we render using the center of the sprite. So adjust accordingly.
  def render(self,):
    surf = self.getSurface()
    self.game.renderNormalSprite(surf, (self.pos[0] + surf.get_width() // 2, self.pos[1] + surf.get_height() // 2))