from movementHandlers.angleMovement import AngleMovement
from damage.damageDealer import DamageDealer
import funcs 

class Projectile(AngleMovement, DamageDealer):
  # make sure to actually pass in the manager and an image.
  def __init__(self, game, angle, pos, speed, collision, power, damageType, manager, image, timer, type, piercing):
    AngleMovement.__init__(self, game, angle, pos, speed, collision)
    DamageDealer.__init__(self, damageType, power)
    self.piercing = piercing
    self.image = image
    self.manager = manager
    self.timer = timer
    self.type = type

  def copy(self,):
    return Projectile(self.game, self.angle, self.pos.copy(), self.speed, self.collision, self.damage, self.damageType, self.manager, self.image, self.timer, self.type, self.piercing)

  def getRenderPos(self):
    surf = self.manager.getCachedSurface(self.image, funcs.radianToDegree(self.angle))
    return (int(self.pos[0] + surf.get_width() // 2), int(self.pos[1] + surf.get_height() // 2))

  # hit as in like hit an entity (if that makes sense)
  def hit(self, entity):
    entity.addDamage(self)

  def update(self, tilemap, ):
    self.timer -= 0.1
    return AngleMovement.update(self, tilemap, ) or self.timer <= 0

  def getSurface(self,):
    return self.manager.getCachedSurface(self.image, funcs.radianToDegree(self.angle))

  # we render using the center of the sprite. So adjust accordingly.
  def render(self,):
    surf = self.getSurface()
    self.game.renderNormalSprite(surf, (self.pos[0] + surf.get_width() // 2, self.pos[1] + surf.get_height() // 2))