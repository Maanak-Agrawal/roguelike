class DamageDealer:
  def __init__(self, damageType, damage):
    self.damageType = damageType
    self.damage = damage

  def getDamage(self, damagableEnity):
    return self.damage
 