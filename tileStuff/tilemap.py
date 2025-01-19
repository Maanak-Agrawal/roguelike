from funcs import *

from proceduralGen.labyrinthCreator import LabyrinthCreator


NEIGHBOR_OFFSETS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 0), (0, 1), (1, -1), (1, 0), (1, 1)]
PHYSICS_TILES = {'wall',}

class TileMap:
  def __init__(self, game) -> None:
    self.game = game
    self.tileSize: int = 16
    self.mapCreator = LabyrinthCreator(game, PHYSICS_TILES,)
    self.tiles = self.mapCreator.tiles

    # will store a coord, and will lead to all tiles neighboring it
    self.cachedNeighbors = {}

    # double dict. 1) margin 2) offset
    # leads to all tiles on screen
    self.cachedScreenTiles = {0: {},}


  def tileAt(self, coord):
    coord = (coord[0] // self.tileSize, coord[1] // self.tileSize)
    return self.tiles[coord] if coord in self.tiles else None

  def tilesAround(self, coord,):
    # convert the coord to a tuple and tile coord
    coordTiled = (int(coord[0] // self.tileSize), int(coord[1] // self.tileSize))
    if coordTiled in self.cachedNeighbors:
      return self.cachedNeighbors[coordTiled]
    tiles = []
    for offset in NEIGHBOR_OFFSETS:
      loc = (coordTiled[0] + offset[0], coordTiled[1] + offset[1])
      if loc in self.tiles:
        tiles.append(self.tiles[loc])

    self.cachedNeighbors[coordTiled] = tiles    
    return tiles

  def physicsTilesAround(self, coord,):
    physicsTiles = []
    for tile in self.tilesAround(coord,):
      if tile.solid:
        physicsTiles.append(tile)
    return physicsTiles

  # this needs a rename
  def typeTilesAround(self, goalType, coord,):
    goalTiles = []
    for tile in self.tilesAround(coord,):
      if tile.type == goalType:
        goalTiles.append(tile)

  def tilesOnScreen(self, surf, offset=(0,0), margin=0):
    if margin not in self.cachedScreenTiles:
      self.cachedScreenTiles[margin] = {}      
    if offset not in self.cachedScreenTiles[margin]:
      self.cachedScreenTiles[margin][offset] = []
    else:
      return self.cachedScreenTiles[margin][offset]

    for x in range(offset[0] // self.tileSize - margin, (offset[0] + surf.get_width()) // self.tileSize + 1 + margin):
      for y in range(offset[1] // self.tileSize - margin, (offset[1] + surf.get_height()) // self.tileSize + 1 + margin):
        pos = (x, y)
        if pos in self.tiles:
          tile = self.tiles[pos]
          self.cachedScreenTiles[margin][offset].append(tile)

    return self.cachedScreenTiles[margin][offset]

  def render(self, surf, offset=(0,0)):
    # so surf isnt really used to actually render (not in this function at least)
    # its used to help only render the things on screen
    if offset in self.cachedScreenTiles:
      for tile in self.cachedScreenTiles[0][offset]:
        tile.render(self.tileSize)
    else:
      l = []
      for x in range(offset[0] // self.tileSize, (offset[0] + surf.get_width()) // self.tileSize + 1):
        for y in range(offset[1] // self.tileSize, (offset[1] + surf.get_height()) // self.tileSize + 1):
          pos = (x, y)
          if pos in self.tiles:
            tile = self.tiles[pos]
            l.append(tile)
            tile.render(self.tileSize, )

      self.cachedScreenTiles[0][offset] = l
