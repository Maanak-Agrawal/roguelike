from particles.projectile import Projectile


class EffectProjectile(Projectile):
  def __init__(self, game, angle, pos, speed, collision=False, power=1, manager=None, image=None, timer=50, effect=None, piercing=1):
    super().__init__(game, angle, pos, speed, collision, power, manager, image, timer, 'effect', piercing)
    self.effect = effect

  def copy(self,):
    return EffectProjectile(self.game, self.angle, self.pos.copy(), self.speed, self.collision, self.power, self.manager, self.image, self.timer, self.effect.copy(), self.piercing)

  def hit(self, entity):
    entity.hp -= self.power
    self.effect.addTarget(entity)

  def update(self, tilemap):
    self.effect.update()
    
    return super().update(tilemap)