from loot.elementalEffects import ElementalItem, Fire, Poison
from loot.inventory import Inventory
from damage.damageDealer import DamageDealer

import pygame

class ItemManager:
  def __init__(self, game):
    self.game = game
    self.items = []
    self.itemData = self.getItemData()
    self.inventory = Inventory()
  
  def getItemData(self,):
    items = {
      # not actually a fireball (i wish)
      'fireball': ElementalItem(self.game, 'common', 'fireball', 'nothing currently', (0, 0), self.game.assets['redBullet']['small'], 'active', 300, Fire(260, None, DamageDealer('fire', 15/260))),
      'poisonball': ElementalItem(self.game, 'rare', 'Poison Ball', 'nothing rn', (0,0,), self.game.assets['redBullet']['small'], 'active', 300, Poison(480, None, DamageDealer('poison', 15/480), 0.5))
    }

    return items
  
  def placeItem(self, itemID, pos):
    try:
      item = self.itemData[itemID].copy()
      item.worldPos = pos
      self.items.append(item)
    except:
      print(f'ITEMID {itemID} DOES NOT EXIST')
      raise IndexError

  def update(self,):
    for item in self.items:
      item.update(pygame.key.get_pressed()[pygame.K_RSHIFT], self.inventory, self.game.player)
      # if you wanna see how elemental effects work, uncomment this, run the game, then click 'e' (make sure theirs only 1 enemy and you can see it).
      # if pygame.key.get_pressed()[pygame.K_e]:
      #   item.apply(self.game.enemyManager.enemies[0])
