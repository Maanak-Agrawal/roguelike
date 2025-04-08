import pygame
from funcs import *

class Tile(): # has a lot of base systems and helper functions, this isnt doing any work directly.
  def __init__(self, game, pos, img, tileType, physicsTiles):
    self.game = game
    self.pos = pos
    self.type = tileType
    self.img = img
    # used for collisions and other logic
    self.solid = self.isSolid(physicsTiles)

  def isSolid(self, physicsTiles):
    return self.type in physicsTiles

  def changeType(self, tileType, physicsTiles):
    self.type = tileType
    self.solid = self.isSolid(physicsTiles)

  def render(self, tileSize):
    c = (145, 0, 0) if self.solid else (4, 8, 2)
    if self.type == 'SPECIAL':
      c = (255, 255, 255)
    # self.game.renderNormalSprite(self.img, (self.pos[0] * tileSize, self.pos[1] * tileSize), self.solid, c)
    self.game.renderNormalSprite(self.img, (self.pos[0] * tileSize, self.pos[1] * tileSize), self.type == 'SPECIAL', c)

  def getRect(self, tileSize):
    return pygame.Rect(self.pos[0] * tileSize, self.pos[1] * tileSize, tileSize, tileSize)

  def __str__(self,):
    return f'Tile: {self.pos} {self.type}'
