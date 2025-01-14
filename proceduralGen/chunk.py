import pygame

class Chunk:
  def __init__(self, pos, size):
    self.pos = pos
    self.size = size * 2
    # this will already be autotiled
    self.tiles = {}
    # will be randomly placed enemies
    self.enemies = []

  def addTile(self, loc, tile):
    self.tiles[loc] = tile

  def addEnemy(self, enemy):
    self.enemies.append(enemy)
  
  def setSize(self,):
    size = [0, 0]
    processedCoordinates = set()
    for tileLoc in self.tiles:
      tile = self.tiles[tileLoc]
      if tile.pos[0] not in processedCoordinates:    
        size[0] += 1
        processedCoordinates.add(tile.pos[0])
      if tile.pos[1] not in processedCoordinates:    
        size[1] += 1
        processedCoordinates.add(tile.pos[1])
      else:
        continue
      
      if size[0] > self.size:
        print(f'Tile {tile.pos} In chunk {self.pos} (wrong x coordinate)')
        print(self.pos[0] + self.size, self.pos[0] - self.size)
      if size[1] > self.size:
        print(f'Tile {tile.pos} In chunk {self.pos} (wrong y coordinate)')
        print(self.pos[1] + self.size, self.pos[1] - self.size)
    
    self.size = size

  def getRight(self, tiled=True, tileSize=16):
    if tiled:
      return self.pos[0] + self.size[0]
    else:
      return tileSize * (self.pos[0] + self.size[0])

  def getLeft(self, tiled=True, tileSize=16):
    if tiled:
      return self.pos[0] - self.size[0]
    else:
      return tileSize * (self.pos[0] - self.size[0])

  def getTop(self, tiled=True, tileSize=16):
    if tiled:
      return self.pos[1] - self.size[1]
    else:
      return tileSize * (self.pos[1] - self.size[1])
    
  def getBottom(self, tiled=True, tileSize=16):
    if tiled:
      return self.pos[1] + self.size[1]
    else:
      return tileSize * (self.pos[1] + self.size[1])

