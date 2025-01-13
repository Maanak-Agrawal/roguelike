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

    self.tiles = LabyrinthCreator(game, PHYSICS_TILES).tiles

  # this will change once chunks and labyrinths are implemented
  # add an optimization here (cached things)
  def tilesAround(self, coord):
    # convert the coord to a tuple and tile coord
    coordTiled = (int(coord[0] // self.tileSize), int(coord[1] // self.tileSize))
    tiles = []
    for offset in NEIGHBOR_OFFSETS:
      loc = (coordTiled[0] + offset[0], coordTiled[1] + offset[1])
      if loc in self.tiles:
        tiles.append(self.tiles[loc])
    
    return tiles

  def physicsTilesAround(self, coord):
    physicsTiles = []
    for tile in self.tilesAround(coord):
      if tile.solid:
        physicsTiles.append(tile)
  
    return physicsTiles

  # this needs a rename
  def typeTilesAround(self, goalType, coord):
    goalTiles = []
    for tile in self.tilesAround(coord):
      if tile.type == goalType:
        goalTiles.append(tile)

  def visibleRoomsAround(self, surf, offset):
    visibleChunks = []
    for chunk in self.chunks:
      if chunk.pos[0] * self.tileSize <= (offset[0] + surf.get_width()):
        pass

  def render(self, surf, offset=(0,0)):
    # so surf isnt really used to actually render (not in this function at least)
    # its used to help only render the things on screen
    for x in range(offset[0] // self.tileSize, (offset[0] + surf.get_width()) // self.tileSize + 1):
      for y in range(offset[1] // self.tileSize, (offset[1] + surf.get_height()) // self.tileSize + 1):
        pos = (x, y)
        if pos in self.tiles:
          self.tiles[pos].render(self.tileSize, )

# how the chunks need to handle rendering (these room pos is in game space (not tilesize))
# if (room.pos[0] <= (offset[0] + surf.get_width()) + room.size[0] and room.pos[0] >= offset[0] - room.size[0]):
#   if (room.pos[1] <= (offset[1] + surf.get_height()) + room.size[1] and room.pos[1] >= offset[1] - room.size[1]):
