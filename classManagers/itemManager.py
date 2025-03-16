from loot.items import Item, ElementalItem, PoisonEffect, FireEffect
from loot.inventory import ActualInventory

import pygame

class ItemManager:
  def __init__(self, game):
    self.game = game
    self.items = []
    self.itemData = self.getItemData()
    self.inventory = ActualInventory()
  
  def getItemData(self,):
    items = {
      # not actually a fireball (i wish)
      'fireball': ElementalItem(self.game, 50, 'fireball', 'Shoots fireball', (0, 0), self.game.assets['baseProjectile'], 'active', FireEffect(260, 0.2)),
      'poisonball': ElementalItem(self.game, 50, 'posionball', 'Shoots poisonball', (0, 0), self.game.assets['baseProjectile'], 'active', PoisonEffect(260, 0.015, 0.15))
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
