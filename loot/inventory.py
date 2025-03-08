# I JUST MOCKED THIS UP, THIS IS 1000% LIABLE FOR CHANGE!

class Inventory:
  def __init__(self, game):
    self.game = game
    self.slotCapacity = 16

    self.slots = self.fillUpSlots

    self.swapItem = None

  def fillUpSlots(self,):
    slots = {}
    for i in range(self.slotCapacity):
      slots[i] = None

  def addItem(self, slot, item):
    if slot:
      if not self.slots[slot]:
        self.slots[slot] = item
      else:
        self.swapItem = self.slots[slot] # this will store the item that was their before and move it to the first place it can.
        self.slots[slot] = item
    else: # basically just inserts the slot at the first available slot if there is no slot specified.
      self.swapItem = item

    if self.swapItem:
      for i in self.slots:
        if (not self.slots[i]):
          self.slots[i] = self.swapItem
          break
  
  def removeItem(self, slot):
    self.slots[slot] = None
