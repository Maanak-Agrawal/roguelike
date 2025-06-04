# composition (no need for Element)
class DamageDealer:
  def __init__(self, damageType, damage):
    self.damageType = damageType
    self.damage = damage

  # extra paramater because im prob gonna extend to have percentage based damage
  def getDamage(self, damagableEnity):
    return self.damage
  