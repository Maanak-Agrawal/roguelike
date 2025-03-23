from funcs import *

class Item:
  def __init__(self, game, rarity, name, description, pos, img, type):
    self.game = game
    self.img = img
    self.name = name
    self.rarity = rarity
    self.description = description

    self.worldPos = pos

    self.inWorld = True

    self.type = type # will be passive/active

  def copy(self,):
    return Item(self.game, self.rarity, self.name, self.description, self.worldPos, self.img, self.type)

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
    if pickup and self.canPickup(player):
      inventory.addItem(self, player.pos.copy())
      self.inWorld = False

  # item updates handled here:
  def inventoryUpdate(self,):
    pass

  def render(self,):
    self.game.renderNormalSprite(self.img, self.worldPos,)

