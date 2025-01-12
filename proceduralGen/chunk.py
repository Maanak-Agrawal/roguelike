import pygame

class Chunk:
  def __init__(self, pos, size):
    self.pos = pos
    self.size = size
    # this will already be autotiled
    self.tiles = {}
    # will be randomly placed enemies
    self.enemies = []

  def addTile(self, loc, tile):
    self.tiles[loc] = tile

  def addEnemy(self, enemy):
    self.enemies.append(enemy)
