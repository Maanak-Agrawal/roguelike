from loot.items import Item

class ElementalItem(Item):
  def __init__(self, eventHandler,  game, rarity, name, description, pos, img, type, cd, effect):
    super().__init__(eventHandler, game, rarity, name, description, pos, img, type,)
    self.cd = cd
    self.curCd = cd
    self.effect = effect

  def copy(self,):
    return ElementalItem(self.eventHandler,self.game, self.rarity, self.name, self.description, self.worldPos, self.img, self.type, self.cd, self.effect)
  
  def inventoryUpdate(self):
    if self.curCd > 0:
      self.curCd -= 1
    super().inventoryUpdate()

  def apply(self, entity):
    if self.curCd  == 0:
      self.eventHandler.dispatch('effect', data={'sender': self, 'reciever': entity, 'effect': self.effect})
      self.curCd = self.cd

