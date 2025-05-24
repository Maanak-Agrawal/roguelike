from particles.projectile import Projectile

class EffectProjectile(Projectile):
  def __init__(self, game, angle, pos, speed, collision, power, damageType, manager, image, timer, type, piercing, effects):
    super().__init__(game, angle, pos, speed, collision, power, damageType, manager, image, timer, type, piercing)
    self.effects = effects
  
  def copy(self,):
    return EffectProjectile(self.game, self.angle, self.pos.copy(), self.speed, self.collision, self.damage, self.damageType, self.manager, self.image, self.timer, self.type, self.piercing, self.effects.copy())

  def hit(self, entity):
    for effect in self.effects:
      entity.addEffect(effect.copy(entity))
    super().hit(entity)