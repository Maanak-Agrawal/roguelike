from proceduralGen.walker import Walker
from funcs import *

from tileStuff.tile import Tile
from proceduralGen.chunk import Chunk

import pygame
import random

# create premature tiles (not gonna make sense)
# Walker updates - Check if that position is in tiles already. A) No create tile. B) Create tile
# these tiles will be randomized (trap floor or wall) - random.random < 75 -> floor

# fix shape (main worry)

# after we are done (exit while loop)
# Go through all of the tile
# Make walls on borders to start


# after we are done with that (autotiling)
# Seperate the tiles into chunks (create chunk class)
# Throw all of this info into a labyrinth (class)


# info chunk class:
# The position the chunk stores is the center of a chunk
# Tiles in the chunks can be 16 in each direction from the center of a chunk

class LabyrinthCreator():
  def __init__(self, game, physicsTiles):
    self.game = game
    self.goalPoints = self.generatePoints()
    self.walkers = []
    self.tiles = {}
    self.chunks = {}

    self.generate(physicsTiles)
    self.autotile(physicsTiles)
    self.fixChunkSize()

    for loc in self.chunks:
      chunk = self.chunks[loc]
      for loc2 in self.chunks:
        chunk2 = self.chunks[loc]
        if chunk == chunk2:
          continue

        # check for overlap

  # these will get us the 4 points our walkers will use as the heuristics
  def generatePoints(self):
    # constant
    MIN_DISTANCE = 66

    # start by generating a point that is near (0, 0)
    # also make sure that (0, 0 is included.)
    points = []
    # so this is always going to work. 100% of the time
    startPos = (random.randint(-10, -1), random.randint(-10, 1))
    point = startPos
    points.append(point)

    # so now generate 3 random points, and make sure that they are far enough away from all other points
    while len(points) < 4:
      good = True
      point = (random.randint(startPos[0] - 100, startPos[0] + 100), random.randint(startPos[1] - 100, startPos[1] + 100))
      # check if this point is far enough away from all other points
      for point2 in points:
        if getDistance(point, point2) < MIN_DISTANCE:
          good = False
      if good:
        points.append(point)

    return points

  # this will get a random assortment of tiles (it wont look good here)
  def generate(self, physicsTiles):
    walkerDict = {
      self.goalPoints[0]: [],
      self.goalPoints[1]: [],
      self.goalPoints[2]: [],
      self.goalPoints[3]: [],
    }

    reachedPoints = []

    create = True
    # the greater this is the less 'tunnels' youll see. Itll be more blocky and complete
    # I like 20-40 tho (its complete in the center with sections off the sides)
    WALKER_LIMIT = 30
    WALKER_STEP_LIMIT = 100

    # the dimensions in which the tiles are created
    tileDimension = (3, 2)

    while create:
      for key in walkerDict:
        if len(walkerDict[key]) == 0 and key not in reachedPoints:
          # create a walker with no step limit to go to that point
          w = Walker([0,0], key, limitSteps=False)
          # now add this walker to the dictionary and the overall list
          walkerDict[key].append(w)
          self.walkers.append(w)

      # now check if we hvae reached all the points yet
      if len(reachedPoints) == len(self.goalPoints):
        break

      # Update the walkers
      for walker in self.walkers.copy():
        if walker not in self.walkers:
          continue
        # first update, and if walker moves in the wrong direction, duplicate
        if walker.update() and len(self.walkers) < WALKER_LIMIT:
          goal = random.choice(self.goalPoints)
          while goal in reachedPoints and goal == walker.goalPos:
            goal = random.choice(self.goalPoints)

          w = Walker(walker.pos, goal, limitSteps=True)
          walkerDict[goal].append(w)
          self.walkers.append(w)


        # creating tiles:
        for x in range(tileDimension[0]):
          pos = (walker.pos[0] + x, walker.pos[1])
          if pos not in self.tiles:
            t = (Tile(self.game, pos, self.game.assets['baseTile'], 'floor', physicsTiles))
            self.tiles[pos] = t
            self.getChunk(pos).addTile(pos, t)


        for y in range(tileDimension[1]):
          pos = (walker.pos[0], walker.pos[1] + y)
          if pos not in self.tiles:
            t = (Tile(self.game, pos, self.game.assets['baseTile'], 'floor', physicsTiles))
            self.tiles[pos] = t
            self.getChunk(pos).addTile(pos, t)


        # now check if walker is at its Goal Position
        if walker.atGoalPoint() and walker.goalPos not in reachedPoints:
          # delete the walkers that have the same goal position
          for walker2 in self.walkers:
            if walker2 in walkerDict[walker.goalPos]:
              self.walkers.remove(walker2)

          walkerDict[walker.goalPos].clear()
          reachedPoints.append(walker.goalPos)
          continue

        if len(reachedPoints) == len(self.goalPoints):
          create = False
          break

        # this is a useful print (the glitch happens a lot)
        # if walker not in walkerDict[walker.goalPos]:
        #   print(f'PROBLEM (after checking if we are at the goal position)\nWALKER: {walker.pos} Goal: {walker.goalPos} NOT IN {walkerDict[walker.goalPos]}')
        #   print('ALL WALKERS (in ^ list)')
        #   for w in walkerDict[walker.goalPos]:
        #     print(w.pos)
        #   print(f'LOOK FOR {walker.pos}\n\n\n\n')

        #   print(f'WALKER IN BIG LIST: {walker in self.walkers}')

        # SO THE ISSUE IS THAT THE DICTIONARY DOESNT CONTAIN THE WALKER FOR SOME REASON
        if walker.stepsTaken >= WALKER_STEP_LIMIT:
          # remove the walker
          if walker in walkerDict[walker.goalPos]:
            walkerDict[walker.goalPos].remove(walker) # <-- Issue
          self.walkers.remove(walker)

  # this will go through the random assortment of tiles and make them follow rules
  def autotile(self, physicsTiles):
    # start with defining the rules for having walls (on the borders)
    # will have an assortment of offsets
    # checks if theres a tile at that offset (on each tile) and if there isnt one at any of them a wall
    wallRules = ((1, 0), (-1, 0), (0, 1), (0, -1))
    for loc in self.tiles:
      tile = self.tiles[loc]
      for neighbor in wallRules:
        if (loc[0] + neighbor[0], loc[1] + neighbor[1]) not in self.tiles:
          # we need a wall here
          tile.changeType('wall', physicsTiles)
          break
        else:
          tile.changeType('floor', physicsTiles)

  # will take in a tile position and shoot out a chunk
  def getChunk(self, pos):
    CHUNK_SIZE = 16 # <-- in tiles

    if pos in self.chunks:
      return self.chunks[pos]
    else:
      for loc in self.chunks:
        chunk = self.chunks[loc]
        size = chunk.size
        chunk.size = CHUNK_SIZE
        tempPos = [((pos[0] // CHUNK_SIZE) * CHUNK_SIZE), ((pos[1] // CHUNK_SIZE) * CHUNK_SIZE)]
        if tempPos[0] >= chunk.pos[0] and tempPos[0] <= chunk.pos[0] + CHUNK_SIZE and tempPos[1] >= chunk.pos[1] and tempPos[1] <= chunk.pos[1] + CHUNK_SIZE:
          chunk.size = size
          return chunk
        chunk.size = size
    
    # create a chunk since there isnt one available and return it
    return self.makeChunk(pos, CHUNK_SIZE)

  # will create a chunk at the closest position to a tile position
  # will not overlap with other chunks
  def makeChunk(self, pos, CHUNK_SIZE):
    CHUNK_SIZE = CHUNK_SIZE # <-- in tiles
    # round the position to chunksize
    cPos = list(pos)
    cPos[0] = ((cPos[0] // CHUNK_SIZE) * CHUNK_SIZE)
    cPos[1] = ((cPos[1] // CHUNK_SIZE) * CHUNK_SIZE)

    if tuple(cPos) in self.chunks:
      if pos[0] < cPos[0]:
        # move cPos to the left
        cPos[0] -= CHUNK_SIZE * 2
      elif pos[0] > cPos[0]:
        # move cPos to the right
        cPos[0] += CHUNK_SIZE * 2

      if pos[1] < cPos[1]:
        # move cPos up
        cPos[1] -= CHUNK_SIZE * 2
      elif pos[1] > cPos[1]:
        # move cPos down
        cPos[1] += CHUNK_SIZE * 2

    # so now pos is correct, so make the chunk (empty currently)
    c = Chunk(cPos, CHUNK_SIZE)
    self.chunks[tuple(cPos)] = c
    return c

  def fixChunkSize(self):
    for chunkPos in self.chunks:
      chunk = self.chunks[chunkPos]
      chunk.setSize()
      print(chunk.size)
