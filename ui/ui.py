from ui.crosshair import Crosshair

class UI():
  def __init__(self, game):
    self.game = game
    self.crosshair = Crosshair(self.game)

  def update(self, inventory, uiDisp, offset=(0, 0)):
    # update all ui elements
    self.crosshair.updatePos(offset)
    self.crosshair.render()
    inventory.render(uiDisp)
