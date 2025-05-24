from loot.elementalEffects import ElementalItem, Fire
from damage.damageDealer import DamageDealer

class ItemManager:
  def __init__(self, game, font):
    self.game = game
    self.items = []
    self.itemData = self.getItemData(font)
  
  def getItemData(self, font):
    items = {
      # not actually a fireball (i wish)
      'fireball': ElementalItem(self.game, 'common', font.createText('Fireball', (0, 0)), font.createText('shoots a fireball', (0, 0)), (0, 0), self.game.assets['redBullet']['small'], 'active', ['manualInput'], 300, Fire(260, None, DamageDealer('fire', 15/260))),

      # trying to make an actual passive
      'fireArrow': ElementalItem(self.game, 'common', font.createText('Fire Arrow', (0, 0)), font.createText('Turns your bullets into fire arrows.', (0, 0)), (0, 0), self.game.assets['redBullet']['medium'], 'passive', ['shooting'], 1, Fire(60, None, DamageDealer('fire', 5/60)))
    }

    return items
  
  def placeItem(self, itemID, pos):
    try:
      item = self.itemData[itemID].copy()
      item.setPos(pos)
      self.items.append(item)
    except:
      print(f'ITEMID {itemID} DOES NOT EXIST')
      print(self.itemData)
      raise KeyError

  def update(self, player, pickup):
    for item in self.items:
      item.update(pickup, player.inventory, player)
