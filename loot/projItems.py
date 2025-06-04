from loot.elementalEffects import ElementalItem
# adding event behavior here
class ProjItem(ElementalItem):
  def __init__(self, eventHandler, game, rarity, name, description, pos, img, type, cd, effect):
    super().__init__(eventHandler, game, rarity, name, description, pos, img, type, cd, effect)

  def copy(self):
    return ProjItem(self.eventHandler,self.game, self.rarity, self.name, self.description, self.worldPos, self.img, self.type, self.cd, self.effect)

  def handle(self, event, data=...):
    if (super().handle(event, data)):
      return True

    if (event == 'shoot'):
      self.eventHandler.dispatch('addEffect', data={'sender': self, 'reciever': data['proj'], 'effect': self.effect.copy()})
      return True
