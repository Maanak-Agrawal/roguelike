from funcs import *
from proceduralGen.labyrinthCreator import LabyrinthCreator


NEIGHBOR_OFFSETS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 0), (0, 1), (1, -1), (1, 0), (1, 1)] # this is for collisions
PHYSICS_TILES = {'wall',} # this is for collisions as well. All types of tiles with collisions on (by default) are in here

class TileMap:
  def __init__(self, game):
    self.game = game
    self.tileSize = 16 # constant
    self.tiles = {}# grab tiles

    self.mapCreator = None # check finish init (i wish there was a way to declare it and not set any value)

    # will store a coord, and will lead to all tiles neighboring it
    self.cachedNeighbors = {}

    # leads to all tiles on screen (at a given offset)
    self.cachedScreenTiles = {}

  def finishInit(self, enemyManager):
    self.mapCreator = LabyrinthCreator(self.game, PHYSICS_TILES, enemyManager, self.tileSize) # will create labyrinths
    self.mapCreator.generate(PHYSICS_TILES, enemyManager, self.tileSize)
    self.tiles = self.mapCreator.tiles # grab tiles

  def reset(self, enemyManager):
    self.cachedNeighbors = {}
    self.cachedScreenTiles = {}
    self.mapCreator.generate(PHYSICS_TILES, enemyManager, self.tileSize)
    self.tiles = self.mapCreator.tiles

  # gets the tile at a position
  def tileAt(self, coord):
    coord = (coord[0] // self.tileSize, coord[1] // self.tileSize)
    return self.tiles[coord] if coord in self.tiles else None

  # will get all the tiles bordering a coordinate
  def tilesAround(self, coord,):
    # convert the gamespace coord to a tile coord
    coordTiled = (int(coord[0] // self.tileSize), int(coord[1] // self.tileSize))
    if coordTiled in self.cachedNeighbors: # checks if the coord is cached already
      return self.cachedNeighbors[coordTiled] # return the cache if it is
    tiles = []
    for offset in NEIGHBOR_OFFSETS: # go through the offset
      loc = (coordTiled[0] + offset[0], coordTiled[1] + offset[1])
      if loc in self.tiles: # add the tile to the list if theres a tile there
        tiles.append(self.tiles[loc])

    # store the tiles in the cache
    self.cachedNeighbors[coordTiled] = tiles
    return tiles

  # gets the tiles with collisions around a coordinate
  def physicsTilesAround(self, coord,):
    physicsTiles = []
    for tile in self.tilesAround(coord,): # gets tiles around coord
      if tile.solid: # checks if the tile has collisions
        physicsTiles.append(tile)
    return physicsTiles

  # this needs a rename
  # gets all tiles of a certain type around a coordinate
  def typeTilesAround(self, goalType, coord,):
    goalTiles = []
    for tile in self.tilesAround(coord,):  #gets tiles around coord
      if tile.type == goalType: # checks if the tiles type is what we want
        goalTiles.append(tile)

  def render(self, surf, offset=(0,0)):
    # so surf isnt really used to actually render (not in this function at least)
    # its used to help determine what to render
    if offset in self.cachedScreenTiles:
      self.game.renderNormalSprite(self.cachedScreenTiles[offset], (int(offset[0]), int(offset[1])))
    else:
      surf2 = pygame.Surface((surf.get_size()))
      for x in range(offset[0] // self.tileSize, (offset[0] + surf.get_width()) // self.tileSize + 1): # iterates through all tile x's on screen
        for y in range(offset[1] // self.tileSize, (offset[1] + surf.get_height()) // self.tileSize + 1): # iterates through all tile y's on screen
          pos = (x, y)
          if pos in self.tiles: # checks for the tile, adds it to the list and renders it
            tile = self.tiles[pos]

            p =((tile.pos[0] * self.tileSize) - int(offset[0]), (tile.pos[1] * self.tileSize) - int(offset[1]))
            surf2.blit(tile.img, p)
            color = (255, 0, 0) if tile.type == 'wall' else (4,4, 8) # temporary stuff before we have out
            pygame.draw.rect(surf2, color, pygame.Rect(p[0], p[1], self.tileSize, self.tileSize), 1)

      self.game.renderNormalSprite(surf2, (int(offset[0]), int(offset[1])))
      self.cachedScreenTiles[offset] = surf2