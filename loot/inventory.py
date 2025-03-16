# make a 'Null' item, it literally does nothing (literally.)
class ActualInventory:
  def __init__(self,):
    self.passiveItems = []
    self.activeItem = None # turn into 'Null object'

  def addItem(self, item, pos=(0, 0)):
    oldActive = None
    if item.type == 'passive':
      self.addPassive(item)
    elif item.type == 'active':
      oldActive = self.addActive(item)
      if oldActive:
        oldActive.inWorld = True
        oldActive.worldPos = pos

  def addPassive(self, item):
    self.passiveItems.append(item)
  
  def addActive(self, item):
    oldActive = self.activeItem
    self.activeItem = item
    return oldActive
