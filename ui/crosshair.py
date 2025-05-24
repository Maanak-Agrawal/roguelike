import math
import pygame

class Crosshair:
  def __init__(self, game):
    self.game = game
    self.screenPos = (0, 0)
    self.gamePos = (0, 0)

  def render(self,):
    surf = pygame.Surface((math.pi * 3, math.pi * 3)).convert()
    pygame.draw.circle(surf, (255, 255, 255), (surf.get_width() // 2, surf.get_height() // 2), 4)
    self.game.renderNormal(surf, self.screenPos, ui=True)

  # This is in relation to everything else (non-UI) in the game
  def getGameCoord(self, surf):
    return (self.gamePos[0] - surf.get_width() / 2, self.gamePos[1] - surf.get_height() / 2)

  def updatePos(self, offset=(0, 0)):
    pos = pygame.mouse.get_pos()
    if pos:
      self.screenPos = (pos[0], pos[1])
      self.gamePos = (pos[0] + offset[0], pos[1] + offset[1])
