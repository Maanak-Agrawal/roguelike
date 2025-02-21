from funcs import *

# specialized movement for players. This can further be expanded to support multiple players (each having there own movement keys and movement speeds)
class PlayerMovementHandler():
  # static variable
  keyAxis = {
    'x': ['a', 'd', 'left', 'right'],
    'y': ['w', 's', 'up', 'down'],
  }
    
  # this defines the speed that each key corresponds to
  keyData = {
      'w': -2.5,
      's': 2.5,
      'a': -2.5,
      'd': 2.5,

      'up': -2.5,
      'down': 2.5,
      'left': -2.5,
      'right': 2.5,
  }

  def __init__(self, game):
    self.game = game
    self.movementKeys = {
      'w': False,
      's': False,
      'a': False,
      'd': False,

      'up': False,
      'down': False,
      'left': False,
      'right': False,
    }

    # GIVE IT A SECOND ITLL MAKE SENSE
    self.lengthQueue = 0
    # initalize them as false since they arent included in the queue just yet.
    self.order = {
      'w': False,
      's': False,
      'a': False,
      'd': False,

      'up': False,
      'down': False,
      'left': False,
      'right': False,

    }


  # incrament length and then use that number as the position in the queue
  def addKeyPressed(self, key):
    if key in self.movementKeys:
      self.movementKeys[key] = True

      self.lengthQueue += 1
      self.order[key] = self.lengthQueue

  # decrament length and all positions in the queue greater than the new length
  def releaseKey(self, key):
    if key in self.movementKeys:
      self.movementKeys[key] = False
      self.order[key] = False
      self.lengthQueue -= 1
      # also need to decrament all the values within key
      for key2, number in self.order.items():
        if number != False and number > self.lengthQueue:
          self.order[key2] -= 1

  def getMovement(self,):
    # idea is to get the keys with highest priority and then set our speed to the corresponding data
    highestPriority = [None, None]
    curKey = [None, None]

    for key in self.order:
      if self.order[key] != False:
        if key in self.keyAxis['x']:
          if highestPriority[0] == None:
            highestPriority[0] = self.order[key]
            curKey[0] = key
            continue
          # so now compare the keys
          if self.order[key] > highestPriority[0]:
            highestPriority[0] = self.order[key]
            curKey[0] = key
        else:
          if highestPriority[1] == None:
            highestPriority[1] = self.order[key]
            curKey[1] = key
            continue
          # so now compare the keys
          if self.order[key] > highestPriority[1]:
            highestPriority[1] = self.order[key]
            curKey[1] = key

    # so now we have the key movements. So return the data from our static lists
    movement = [0, 0]    
    if curKey[0] != None:
      movement[0] = self.keyData[curKey[0]]
    if curKey[1] != None:
      movement[1] = self.keyData[curKey[1]]
    return movement
