from misc.element import Element

# the rest of the effects in this file work the same way (just more specific behavior)
# composition! (element not used in this class specifically, but it is used)
class EffectDealer(Element):
  def __init__(self, eventHandler, effectType, dur, entity):
    super().__init__(eventHandler)
    self.effectType = effectType
    self.dur = dur
    self.entity = entity
  
  def copy(self):
    return EffectDealer(self.eventHandler, self.effectType, self.dur, self.entity)

  def apply(self):
    pass

  def update(self):
    if (self.entity.curIFrame == 0):
      self.dur -= 1
    self.apply()    
    return self.dur <= 0.0

