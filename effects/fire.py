from effects.effectDealer import EffectDealer

class Fire(EffectDealer):
  def __init__(self, eventHandler, dur, entity, damageDealer):
    super().__init__(eventHandler, 'fire', dur, entity)
    self.damageDealer = damageDealer

  def copy(self):
    return Fire(self.eventHandler, self.dur, self.entity, self.damageDealer)

  def apply(self):
    self.eventHandler.dispatch('damage', data={'sender': self, 'reciever': self.entity, 'damage': self.damageDealer})

