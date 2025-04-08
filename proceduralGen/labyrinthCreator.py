from proceduralGen.walker import Walker
from funcs import *

from tileStuff.tile import Tile
import random

class LabyrinthCreator():
  def __init__(self, game,):
    self.game = game
    # the points that the walkers will move towards (mostly)
    self.goalPoints = self.generatePoints()
    self.walkers = []
    # all the tiles made by the walkers
    self.tiles = {}


  # these will get us the 4 points our walkers will use as the heuristics
  def generatePoints(self):
    # constant
    MIN_DISTANCE = 100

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
      point = (random.randint(startPos[0] - MIN_DISTANCE * 2, startPos[0] + MIN_DISTANCE * 2), random.randint(startPos[1] - MIN_DISTANCE * 2, startPos[1] + MIN_DISTANCE * 2))
      # check if this point is far enough away from all other points
      for point2 in points:
        if getDistance(point, point2) < MIN_DISTANCE:
          good = False
      if good:
        points.append(point)

    return points

  # this will get a random assortment of tiles (it wont look good here)
  def generate(self, physicsTiles, enemyManager, tileSize):
    # RESET EVERYTHING (for re-usability)
    self.goalPoints = self.generatePoints()
    self.walkers = []
    self.tiles = {}

    # further organize walkers into the different goal points
    walkerDict = {
      self.goalPoints[0]: [],
      self.goalPoints[1]: [],
      self.goalPoints[2]: [],
      self.goalPoints[3]: [],
    }

    # all the points that one or more walkers have reached
    reachedPoints = set()

    enemyPossibleSpawnPoints = set()

    # used to control how long the walkers will move
    create = True
    # the greater this is the less 'tunnels' youll see. Itll be more blocky and complete
    # I like 20-40 tho (its complete in the center with sections off the sides) (dont go above ~500)
    WALKER_LIMIT = 300
    WALKER_STEP_LIMIT = 500

    # the dimensions in which the tiles are created
    tileDimension = (4, 4)

    while create:
      # make sure that all the goal points have at least 1 walker attatched to them (should only trigger once)
      for key in walkerDict:
        if len(walkerDict[key]) == 0 and key not in reachedPoints:
          # create a walker with no step limit to go to that point
          w = Walker([0,0], key, limitSteps=False)
          # now add this walker to the dictionary and the overall list
          walkerDict[key].append(w)
          self.walkers.append(w)

      # now check if all goal points have been reached
      if len(reachedPoints) == len(self.goalPoints):
        break

      # Update the walkers
      for walker in self.walkers.copy():
        # since we modify the list from within the loop, this is to help avoid errors
        if walker not in self.walkers:
          continue
        # first update, and if walker moves in the wrong direction, make a new walker with a different goal point (to help interconnect the points)
        if walker.update() and len(self.walkers) < WALKER_LIMIT:
          # pick a random goal point
          goal = random.choice(self.goalPoints)
          while goal in reachedPoints and goal == walker.goalPos:
            goal = random.choice(self.goalPoints)

          # create & add the walker to the dictionary and the list
          w = Walker(walker.pos, goal, limitSteps=True)
          walkerDict[goal].append(w)
          self.walkers.append(w)


        # creating tiles:
        for x in range(tileDimension[0]):
          pos = (walker.pos[0] + x, walker.pos[1])
          # only create new tiles - do not override old tiles.
          if pos not in self.tiles:
            t = (Tile(self.game, pos, self.game.assets['groundTile']['base'], 'floor', physicsTiles))
            self.tiles[pos] = t
            if random.random() < 0.125:
              enemyPossibleSpawnPoints.add(pos)

        for y in range(tileDimension[1]):
          pos = (walker.pos[0], walker.pos[1] + y)
          # only create new tiles - do not override old tiles.
          if pos not in self.tiles:
            t = (Tile(self.game, pos, self.game.assets['groundTile']['base'], 'floor', physicsTiles))
            self.tiles[pos] = t
            if random.random() < 0.125:
             enemyPossibleSpawnPoints.add(pos)


        # now check if walker is at its goal position (second condition there to ensure no repeats, would error out)
        if walker.atGoalPoint() and walker.goalPos not in reachedPoints:
          # delete the walkers that have the same goal position
          for walker2 in self.walkers:
            if walker2 in walkerDict[walker.goalPos]:
              self.walkers.remove(walker2)
          # delete the list of walkers with the same goal
          walkerDict[walker.goalPos].clear()
          # add the point to the reached ones.
          reachedPoints.add(walker.goalPos)
          continue
        
        # checks if we are actually done creating.
        if len(reachedPoints) == len(self.goalPoints):
          create = False
          break

        # delete the walker if it has moved enough
        if walker.stepsTaken >= WALKER_STEP_LIMIT:
          # remove the walker
          if walker in walkerDict[walker.goalPos]:
            walkerDict[walker.goalPos].remove(walker)
          self.walkers.remove(walker)


    self.fixTileTypes(physicsTiles)
    self.obstacles()
    self.addEnemies(tileSize, enemyManager, enemyPossibleSpawnPoints)
    self.fixTileTypes(physicsTiles)

    self.cullFloorWalls()
    self.autoTile(physicsTiles)
    for _ in range(5):
      self.cullFloorWalls()
    self.autoTile(physicsTiles)

  def obstacles(self,):
    TOTAL_OBSTACLES = 75
    obstaclePositions = set()
    # find open areas (define dimensions and look for a percentage of tiles & the tiles that are floors)      
    OPEN_AREA_DIMENSION = (50, 50)
    WALKER_COUNT_LIMIT = 50
    WALKER_STEP_LIMIT = 50
    for i in range(TOTAL_OBSTACLES):
      start = (0, 0)
      tiles = 0
      free = 0
      pos = random.choice(list(self.tiles.keys()))
      for x in range(OPEN_AREA_DIMENSION[0]):
        for y in range(OPEN_AREA_DIMENSION[1]):
          p = (pos[0] + x, pos[1] + y)
          if (start == (0, 0)):
            start = p
          if p in self.tiles:
            tiles += 1
            if not self.tiles[p].solid:
              free += 1
 
      if tiles >= (OPEN_AREA_DIMENSION[0] * OPEN_AREA_DIMENSION[1]) - ((OPEN_AREA_DIMENSION[0] * OPEN_AREA_DIMENSION[1]) / 4):
        if not (free >= tiles - (tiles / 20)):
          continue
      
      # lay an obstacle
      obstaclePositions.add(start)
      points = [
        start,
        (start[0] + random.randint(OPEN_AREA_DIMENSION[0] - 10, OPEN_AREA_DIMENSION[0]), start[1]), # top right
        (start[0], start[1] + random.randint(OPEN_AREA_DIMENSION[1] - 10, OPEN_AREA_DIMENSION[1])), # bottom left
        (start[0] + random.randint(OPEN_AREA_DIMENSION[0] - 10, OPEN_AREA_DIMENSION[0]), start[1] + random.randint(OPEN_AREA_DIMENSION[1] - 10, OPEN_AREA_DIMENSION[1])), # bottom right
      ]
      # now we want to run walkers between these points:
      goals = {
        points[0]: [],
        points[1]: [],
        points[2]: [],
        points[3]: [],
      }

      reached = set()
      self.walkers = []
      while (len(reached) < 4):
        for p in goals:
          if len(goals[p]) == 0:
            w = Walker(p, p, False)
            while (w.goalPos == w.pos):
              w.pos = random.choice(points)
            self.walkers.append(w)
            goals[p].append(w)

        for walker in self.walkers.copy():
          if walker not in self.walkers:
            continue
          elif walker not in goals[walker.goalPos]:
            self.walkers.remove(walker)
            continue

          if (walker.update() and len(self.walkers) <= WALKER_COUNT_LIMIT):
            w = Walker(walker.pos.copy(), walker.goalPos, True)
            goals[w.goalPos].append(w)
            self.walkers.append(w)

          if tuple(walker.pos) in self.tiles:
            # self.tiles.pop(tuple(walker.pos))
            self.tiles[tuple(walker.pos)] = Tile(self.game, tuple(walker.pos), self.game.assets['groundTile']['base'], 'wall', 'wall') # to see how it works do this

          if walker.stepsTaken >= WALKER_STEP_LIMIT:
            self.walkers.remove(walker)
            goals[walker.goalPos].remove(walker)
            continue

          if (walker.atGoalPoint()):
            reached.add(walker.goalPos)
            goals[walker.goalPos].clear()
            self.walkers.remove(walker)
            continue

  def addEnemies(self, tileSize, enemyManager, enemyPossibleSpawnPoints):
    # now generate enemies.
    enemyClusterCount = 50
    enemies = ['baseEnemy', 'baseGunEnemy']
    enemyPossibleSpawnPoints = list(enemyPossibleSpawnPoints)

    for i in range(enemyClusterCount):
      enemyCount = random.randint(1, 6)
      cPos = random.choice(enemyPossibleSpawnPoints)
      enemyPossibleSpawnPoints.remove(cPos)
      cPos = list(cPos)
      cPos[0] += random.randint(-3, 3)
      cPos[1] += random.randint(-3, 3)
      cPos[0] *= tileSize
      cPos[1] *= tileSize
      for i in range(enemyCount):
        enemyManager.addEnemy(random.choice(enemies), cPos.copy())

  def fixTileTypes(self, physicsTiles):
    # start with defining the rules for having walls (on the borders)
    # will have an assortment of offsets
    # checks if theres a tile at that offset (on each tile) and if there isnt one at any of them make a wall
    wallRules = ((1, 0), (-1, 0), (0, 1), (0, -1))
    for loc in self.tiles:
      tile = self.tiles[loc]
      for neighbor in wallRules:
        if (loc[0] + neighbor[0], loc[1] + neighbor[1]) not in self.tiles:
          # we need a wall here
          tile.changeType('wall', physicsTiles)
          break
    
    shifts = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for loc in self.tiles.copy():
      neighbor = 0
      for shift in shifts:
        newLoc = (loc[0] + shift[0], loc[1] + shift[1])
        if newLoc in self.tiles:
          neighbor += 1      
      if neighbor <= 1:
        self.tiles.pop(loc)

  def autoTile(self, physicsTiles):
    # cull 'useless' walls
    self.cullUselessWalls()

    # flat tops
    self.makeBorderWallTops(physicsTiles)

    # external corners
    self.makeExternalWallTiles(physicsTiles)

    # internal corners
    self.makeInternalWallTiles()

  # ALL OF THE FOLLOWING ARE AUTOTILING FUNCTIONS
  def cullUselessWalls(self,):
    for loc in self.tiles.copy():
      if (self.tiles[loc].type != 'wall'):
        continue

      count = 0
      for shift in [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, -1)]:
        newLoc = (loc[0] + shift[0], loc[1] + shift[1])
        if (newLoc in self.tiles):
          if (self.tiles[newLoc].type == 'wall'):
            count += 1

      if (count > 5 or count < 2):
        self.tiles.pop(loc)

  # corrects the images of walls:
  def makeBorderWallTops(self, physicsTiles):
    wallBorderToAllTiles = {
      # this is mainly gonna be the top, left, right, and bottom ones (since they have the most complex rules to them)
      tuple(sorted([(0, -1), (-1, 0)])): self.game.assets['wallTop']['top'], # left below -> wall 
      tuple(sorted([(0, -1), (1, 0)])): self.game.assets['wallTop']['top'], # right below -> wall
      tuple(sorted([(0, -1), (-1, 0), (1, 0)])): self.game.assets['wallTop']['top'], # right left below -> wall

      tuple(sorted([(0, 1), (-1, 0)])): self.game.assets['wallTop']['bottom'], # left top -> wall
      tuple(sorted([(0, 1), (1, 0)])): self.game.assets['wallTop']['bottom'], # right top -> wall
      tuple(sorted([(0, 1), (-1, 0), (1, 0)])): self.game.assets['wallTop']['bottom'], # right left top -> wall

      tuple(sorted([(1, 0), (0, 1)])): self.game.assets['wallTop']['left'], # top right
      tuple(sorted([(1, 0), (0, -1)])): self.game.assets['wallTop']['left'], # bottom right
      tuple(sorted([(1, 0), (0, 1), (0, -1)])): self.game.assets['wallTop']['left'], # top bottom right

      tuple(sorted([(-1, 0), (0, 1)])): self.game.assets['wallTop']['right'],
      tuple(sorted([(-1, 0), (0, -1)])): self.game.assets['wallTop']['right'],
      tuple(sorted([(-1, 0), (0, 1), (0, -1)])): self.game.assets['wallTop']['right'],
    }
    # Flat border checks
    for loc in self.tiles:
      neighbors = []
      for shift in tuple(sorted([(1, 0), (-1, 0), (0, 1), (0, -1)])):
        newLoc = (loc[0] + shift[0], loc[1] + shift[1])
        if newLoc in self.tiles:
          neighbors.append(shift)

      if tuple(neighbors) in wallBorderToAllTiles:
        tile = self.tiles[loc]        
        tile.img = wallBorderToAllTiles[tuple(neighbors)]
        tile.changeType('wall', physicsTiles)

  def makeExternalWallTiles(self, physicsTiles):
    externalCornerRules = {
      tuple(sorted([(0, 1), (-1, 0)])): self.game.assets['sharpTurnWallTop']['topRight'],
      tuple(sorted([(0, 1), (1, 0)])): self.game.assets['sharpTurnWallTop']['topLeft'],
      tuple(sorted([(0, -1), (-1, 0)])): self.game.assets['sharpTurnWallTop']['bottomRight'],
      tuple(sorted([(0, -1), (1, 0)])): self.game.assets['sharpTurnWallTop']['bottomLeft'],
    }
    modded = []
    for loc in self.tiles:
      neighbors = []
      for shift in tuple(sorted([(1, 0), (-1, 0), (0, 1), (0, -1)])):
        newLoc = (loc[0] + shift[0], loc[1] + shift[1])
        if newLoc in self.tiles:
          if self.tiles[newLoc].type == 'wall':
            neighbors.append(shift)
      
      if tuple(neighbors) in externalCornerRules:
        tile = self.tiles[loc]        
        tile.img = externalCornerRules[tuple(neighbors)]
        modded.append(tile)

    for tile in modded:
      tile.changeType('wall', physicsTiles)
      # tile.type = 'SPECIAL'

    modded.clear()

  def makeInternalWallTiles(self):
    internalCornerRules = {
      tuple(sorted([(0, 1), (-1, 0)])): self.game.assets['smallTurnWallTop']['topRight'],
      tuple(sorted([(0, 1), (1, 0)])): self.game.assets['smallTurnWallTop']['topLeft'],
      tuple(sorted([(0, -1), (-1, 0)])): self.game.assets['smallTurnWallTop']['bottomRight'],
      tuple(sorted([(0, -1), (1, 0)])): self.game.assets['smallTurnWallTop']['bottomLeft'],
    }

    for loc in self.tiles.copy():
      if self.tiles[loc].type != 'wall':
        continue
      wallNeighbors = []
      floorNeighbors = []
      for shift in tuple(sorted([(0, 1), (0, -1), (1, 0), (-1, 0)])):
        newLoc = (loc[0] + shift[0], loc[1] + shift[1])

        if newLoc in self.tiles:
          if self.tiles[newLoc].type == 'wall':
            wallNeighbors.append(shift)
            continue
          if self.tiles[newLoc].type == 'floor':
            floorNeighbors.append(shift)
            continue
      
      wallXCount = 0
      wallYCount = 0
      for shift in wallNeighbors:
        if (shift[1] != 0):            
          wallYCount += 1
          continue

        if (shift[0] != 0):
          wallXCount += 1
          continue

      floorXCount = 0
      floorYCount = 0
      for shift in floorNeighbors:
        if (shift[1] != 0):            
          floorYCount += 1
          continue

        if (shift[0] != 0):
          floorXCount += 1
          continue

      if wallXCount == 1 and wallYCount == 1: # we are at a corner.
        if floorXCount == 0 and floorYCount == 0:
          # make sure the wall isnt a sharp wall. If it is then its invalid.
          kill = False
          for name in self.game.assets['sharpTurnWallTop']:
            img = self.game.assets['sharpTurnWallTop'][name]
            if self.tiles[loc].img == img:
              self.tiles.pop(loc)
              kill = True
              break
          if kill:
            continue
          self.tiles[loc].img = internalCornerRules[tuple(wallNeighbors)]

  # floor-walls are tiles that are identified as 'walls', but dont fit into the wall category within autotiling.
  def cullFloorWalls(self):
    # useless comment here!
    for loc in self.tiles.copy():
      tile = self.tiles[loc]
      if not tile.solid:
        continue

      if tile.img == self.game.assets['groundTile']['base']:
        self.tiles.pop(loc)

