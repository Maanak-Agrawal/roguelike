from funcs import *

class Item:
  def __init__(self, game, rarity, name, description, pos, img, type, triggers):
    self.game = game
    self.img = img
    self.name = name # a 'Text' object.
    self.rarity = rarity
    self.description = description # also a 'Text' object.

    self.worldPos = pos

    self.inWorld = True

    self.type = type # will be passive/active

    self.triggerConditons = triggers

  def triggeredBy(self, event):
    return event in self.triggerConditons

  def setPos(self, pos):
    self.worldPos = pos
    namePos = [pos[0], pos[1] - self.name.getHeight()]
    self.name.setPos(namePos)
    self.description.setPos(pos)

  def copy(self,):
    return Item(self.game, self.rarity, self.name, self.description, self.worldPos, self.img, self.type, self.triggerConditons)

  def canPickup(self, player):
    return getDistance(player.pos, self.worldPos) <= player.lootDetection

  def update(self, pickup, inventory, player):
    if self.inWorld:
      self.worldUpdate(pickup, inventory, player)
    else:
      self.inventoryUpdate()

  # loot would be this:
  def worldUpdate(self, pickup, inventory, player):
    self.render()
    renderName = False
    if self.canPickup(player):
      renderName = True
      # display name
      if (pickup):
        inventory.addItem(self, player.pos.copy())
        self.inWorld = False

    self.name.update(renderName)

  # here to regulate any variables that need it (mostly for subclasses.)
  def inventoryUpdate(self,):
    pass

  # this is the activation method.
  def apply(self,):
    pass

  def render(self,):
    self.game.renderNormal(self.img, self.worldPos,)

