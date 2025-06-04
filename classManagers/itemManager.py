from effects.fire import Fire
from effects.poison import Poison
from loot.projItems import ProjItem
from damage.damageDealer import DamageDealer

# places and updates items, while also storing them
class ItemManager:
  def __init__(self, eventHandler, game, font):
    self.game = game
    self.items = []
    self.itemData = self.getItemData(eventHandler, font)
  
  def getItemData(self, eventHandler, font):
    items = {
      # trying to make an actual passive
      'fireArrow': ProjItem(eventHandler, self.game, 'common', font.createText('Fire Arrow', (0, 0)), font.createText('Turns your bullets into fire arrows.', (0, 0)), (0, 0), self.game.assets['redBullet']['medium'], 'passive', 1, Fire(eventHandler, 60, None, DamageDealer('fire', 5/60))),
      'poisonArrow': ProjItem(eventHandler, self.game, 'uncommon', font.createText('Poision', (0, 0)), font.createText('Causes bullets to inflict poison!', (0, 0)), (0, 0), self.game.assets['redBullet']['small'], 'passive', 1, Poison(eventHandler, 60, None, DamageDealer('poison', 10/60), 0.5))
    }

    return items
  
  def placeItem(self, itemID, pos):
    item = self.itemData[itemID].copy()
    item.setPos(pos)
    self.items.append(item)

  def update(self, player, pickup):
    for item in self.items:
      item.update(pickup, player)
