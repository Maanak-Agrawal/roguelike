import funcs
import pygame

class Crosshair:
  def __init__(self, game):
    self.game = game
    self.gamePos = None

  def getMousePosition(self,):
    mousePos = pygame.mouse.get_pos()

    # convert this to the smaller screen (this corrects the position to what the game expects)
    pos = ((mousePos[0]) / 2, (mousePos[1]) / 2)
    return pos

  def getGameCoord(self,):
    return self.gamePos

  def updatePos(self, offset=(0, 0)):
    pos = self.getMousePosition()
    if pos:
      # now convert that position to gamespace and set it to our position
      self.gamePos = (pos[0] + offset[0], pos[1] + offset[1])
