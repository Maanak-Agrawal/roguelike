import pygame, math
from ui.crosshair import Crosshair

class UI():
  def __init__(self, game):
    self.game = game
    self.crosshair = Crosshair(self.game)

  def update(self, offset=(0, 0)):
    # update all ui elements
    self.crosshair.updatePos(offset)

    # also render them (not implemented just yet)
    surf = pygame.Surface((math.pi * 4,math.pi * 4))
    pygame.draw.circle(surf, (255, 255, 255), (surf.get_width() // 2, surf.get_height() // 2), 2)
    surf.set_colorkey((0, 0, 0))
    surf.convert_alpha()
    pos = self.crosshair.getGameCoord()
    self.game.renderNormalSprite(surf, (pos[0] - surf.get_width() // 2, pos[1] - surf.get_height() // 2))