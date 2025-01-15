import pygame
from funcs import *

class Tile():
  def __init__(self, game, pos, img, tileType, physicsTiles) -> None:
    self.game = game
    self.pos = pos
    self.type = tileType
    self.img = img
    self.solid = self.isSolid(physicsTiles)

    # so this is used in pathfinding, since we use tiles as our nodes for our graph
    self.prevNode = None

  def isSolid(self, physicsTiles) -> bool:
    return self.type in physicsTiles

  def changeType(self, tileType, physicsTiles):
    self.type = tileType
    self.solid = self.isSolid(physicsTiles)

    # add logic to modify graph here

  def getRect(self, tileSize):
    return pygame.Rect(self.pos[0] * tileSize, self.pos[1] * tileSize, tileSize, tileSize)

  def render(self, tileSize,):
    color = (255, 0, 0) if self.type == 'wall' else (4,4, 8)
    self.game.renderNormalSprite(self.img, ((self.pos[0] * tileSize), (self.pos[1] * tileSize)), outlined=True, outlineColor=color)

  def __str__(self,):
    return f'Tile: {self.pos} {self.type}'
