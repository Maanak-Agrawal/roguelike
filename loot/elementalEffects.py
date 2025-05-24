from loot.items import Item

class ElementalItem(Item):
  def __init__(self, game, rarity, name, description, pos, img, type, triggerCondition, cd, effect):
    super().__init__(game, rarity, name, description, pos, img, type, triggerCondition)
    self.cd = cd
    self.curCd = cd
    self.effect = effect

  def copy(self,):
    return ElementalItem(self.game, self.rarity, self.name, self.description, self.worldPos, self.img, self.type, self.triggerConditons.copy(), self.cd, self.effect)
  
  def inventoryUpdate(self):
    if self.curCd > 0:
      self.curCd -= 1
    super().inventoryUpdate()

  def apply(self, entity):
    if self.curCd  == 0:
      entity.addEffect(self.effect.copy(entity))
      self.curCd = self.cd

#-------------------------------------------------------EFFECTS--------------------------------------------------------------
class EffectDealer():
  def __init__(self, effectType, dur, entity):
    self.effectType = effectType
    self.dur = dur
    self.entity = entity
  
  def copy(self, entity):
    return EffectDealer(self.effectType, self.dur, entity)

  def apply(self, modifiers):
    pass

  def update(self, modifiers):
    self.apply(modifiers)

    self.dur -= 1
    return self.dur <= 0.0
  
class Poison(EffectDealer):
  def __init__(self, dur, entity, damageDealer, slow):
    super().__init__('poison', dur, entity)
    self.damageDealer = damageDealer
    self.slow = slow
  
  def copy(self, entity):
    return Poison(self.dur, entity, self.damageDealer, self.slow)

  def apply(self, modifiers):
    self.entity.speed = (self.entity.baseSpeed * self.slow) * modifiers[self.effectType]

    self.entity.addDamage(self.damageDealer) # modifier handling is done within the damagableEntity class for damage, but not for effects.

class Fire(EffectDealer):
  def __init__(self, dur, entity, damageDealer):
    super().__init__('fire', dur, entity)
    self.damageDealer = damageDealer

  def copy(self, entity):
    return Fire(self.dur, entity, self.damageDealer)

  def apply(self, modifiers):
    self.entity.addDamage(self.damageDealer)

