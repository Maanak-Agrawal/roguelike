from movementHandlers.angleMovement import AngleMovement
from damage.damageDealer import DamageDealer
from loot.elementalEffects import EffectDealer
import funcs 

class Projectile(AngleMovement, DamageDealer):
  # make sure to actually pass in the manager and an image.
  def __init__(self, game, angle, pos, speed, collision, power, damageType, manager, image, timer, type, piercing, additionalEffects=[]):
    AngleMovement.__init__(self, game, angle, pos, speed, collision)
    DamageDealer.__init__(self, damageType, power)
    self.piercing = piercing
    self.image = image
    self.manager = manager
    self.timer = timer
    self.type = type
    self.additionalEffects = additionalEffects

  def copy(self,):
    return Projectile(self.game, self.angle, self.pos.copy(), self.speed, self.collision, self.damage, self.damageType, self.manager, self.image, self.timer, self.type, self.piercing, self.additionalEffects.copy())

  def getSurf(self):
    return self.manager.getCachedSurface(self.image, funcs.radianToDegree(self.angle))

  # hit as in like hit an entity (if that makes sense)
  def hit(self, entity):
    entity.addDamage(self)
    if (len(self.additionalEffects) > 0):
      for damageOrEffect in self.additionalEffects:
        if (isinstance(damageOrEffect, DamageDealer)):
          entity.addDamage(damageOrEffect.copy(entity))
        elif (isinstance(damageOrEffect, EffectDealer)):
          entity.addEffect(damageOrEffect.copy(entity))

  def update(self, tilemap, ):
    self.timer -= 0.1
    return AngleMovement.update(self, tilemap, ) or self.timer <= 0

  def render(self,):
    surf = self.getSurf()
    self.game.renderNormal(surf, self.pos)