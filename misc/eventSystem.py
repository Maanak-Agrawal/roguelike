from loot.projItems import ProjItem

class EventHandler:
  def __init__(self, game):
    self.game = game

  def dispatch(self, event, data=None):
    '''
    data is expected to have a 'reciever', and sender key (dictionary), and all parameters needed to handle the event.
    If a return is expected, then fill in data with a return key called 'return', make sure its initialized to a list with 1 Null element inside it. This list has to be stored as a variable so that it can be accessed later (while also being modified)
    Example, healing, the recipient is the player (reciever = player obj), and they heal by 15. So 'heal' = 15, and player.heal will know how much
    to heal, and that it should heal.
    '''
    if (data == None):
      print('Warning. Somewhere, no data is being passed in. Please at least manually pass in a "NULL" string or something.')
      return

    toReturn = False
    if ('return' in data ):
      toReturn = True
    reciever = data.pop('reciever')
    reciever.handle(event, data)
    if (toReturn == True):
     return data['return']
    