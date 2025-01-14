import pygame
from funcs import *
from tileStuff.tile import Tile

from proceduralGen.labyrinthCreator import LabyrinthCreator

# will make sense later tyler, i just premade some things
NEIGHBOR_OFFSETS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 0), (0, 1), (1, -1), (1, 0), (1, 1)]

PHYSICS_TILES = {'wall',}

class TileMap:
  def __init__(self, game) -> None:
    self.game = game
    self.tileSize: int = 16

    self.chunks = LabyrinthCreator(game, PHYSICS_TILES).chunks

  def getChunk(self, coord):
    # if no chunks are found then there is A) a glitch or B) Im experimenting
    for chunk in self.chunks:
      if coord[0] >= chunk.getLeft(tiled=False, tileSize=self.tileSize) and coord[0] <= chunk.getRight(tiled=False, tileSize=self.tileSize) and coord[1] >= chunk.getTop(tiled=False, tileSize=self.tileSize) and coord[1] <= chunk.getBottom(tiled=False, tileSize=self.tileSize):
        return chunk
      
    return None

  # this is also 'loaded' chunks in other games. Chunks that recieve updates are gonna be here      
  def visibleChunks(self, offset, surf):
    visibleChunks = []
    for chunk in self.chunks:
      if chunk.getLeft(tiled=False, tileSize=self.tileSize) <= (offset[0] + surf.get_width()) and chunk.getRight(tiled=False, tileSize=self.tileSize) >= (offset[0] - surf.get_width()) and chunk.getTop(tiled=False, tileSize=self.tileSize) <= (offset[1] + surf.get_height()) and chunk.getBottom(tiled=False, tileSize=self.tileSize) >= (offset[1] - surf.get_height()):
        visibleChunks.append(chunk)
    
    return visibleChunks


  # this will change once chunks and labyrinths are implemented
  # add an optimization here (cached things)
  def tilesAround(self, coord, offset, surf):
    chunks = self.visibleChunks(offset, surf)
    # convert the coord to a tuple and tile coord
    coordTiled = (int(coord[0] // self.tileSize), int(coord[1] // self.tileSize))
    tiles = []
    for offset in NEIGHBOR_OFFSETS:
      loc = (coordTiled[0] + offset[0], coordTiled[1] + offset[1])
      for chunk in chunks:
        if loc in chunk.tiles:
          tiles.append(chunk.tiles[loc])
    
    return tiles

  def physicsTilesAround(self, coord, offset, surf):
    physicsTiles = []
    for tile in self.tilesAround(coord, offset, surf):
      if tile.solid:
        physicsTiles.append(tile)
    print(physicsTiles)
    return physicsTiles

  # this needs a rename
  def typeTilesAround(self, goalType, coord, offset, surf):
    goalTiles = []
    for tile in self.tilesAround(coord, offset, surf):
      if tile.type == goalType:
        goalTiles.append(tile)

  def render(self, surf, offset=(0,0)):
    # so surf isnt really used to actually render (not in this function at least)
    # its used to help only render the things on screen
    for x in range(offset[0] // self.tileSize, (offset[0] + surf.get_width()) // self.tileSize + 1):
      for y in range(offset[1] // self.tileSize, (offset[1] + surf.get_height()) // self.tileSize + 1):
        pos = (x, y)
        for chunk in self.visibleChunks(offset, surf):
          if pos in chunk.tiles:
            chunk.tiles[pos].render(self.tileSize, )

