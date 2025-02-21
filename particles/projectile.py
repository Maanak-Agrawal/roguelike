from movementHandlers.angleMovement import AngleMovement
from funcs import *

class Projectile(AngleMovement):
  def __init__(self, game, angle, pos, speed, collision=False, power=1, manager=None, image=None, timer=50):
    super().__init__(game, angle, pos, speed, collision)
    self.power = power
    self.image = image
    self.manager = manager
    self.timer = timer

  def getRenderPos(self):
    surf = self.manager.getCachedSurface(self.image, radianToDegree(self.angle))
    return (int(self.pos[0] + surf.get_width() // 2), int(self.pos[1] + surf.get_height() // 2))


  def update(self, tilemap, ):
    self.timer -= 0.1
    return super().update(tilemap, )

  def getSurface(self,):
    return self.manager.getCachedSurface(self.image, radianToDegree(self.angle))

  # we render using the center of the sprite. So adjust accordingly.
  def render(self,):
    surf = self.getSurface()
    self.game.renderNormalSprite(surf, (self.pos[0] + surf.get_width() // 2, self.pos[1] + surf.get_height() // 2))