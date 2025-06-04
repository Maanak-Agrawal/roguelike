from effects.effectDealer import EffectDealer

# STILL NEEDS TO BE FIXED!!  
class Poison(EffectDealer):
  def __init__(self, eventHandler, dur, entity, damageDealer, slow):
    super().__init__(eventHandler,'poison', dur, entity)
    self.damageDealer = damageDealer
    self.slow = slow
  
  def copy(self):
    return Poison(self.eventHandler, self.dur, self.entity, self.damageDealer, self.slow)

  def apply(self):
    self.eventHandler.dispatch('damage', data={'sender': self, 'reciever': self.entity, 'damage': self.damageDealer})
    self.eventHandler.dispatch('slow', data={'sender': self, 'reciever': self.entity, 'slow': self.slow, 'type': 'poison'})