from proceduralGen.walker import Walker
from funcs import *

from classManagers.enemyManager import EnemyManager

from tileStuff.tile import Tile
import random

class LabyrinthCreator():
  def __init__(self, game, physicsTiles, enemyManager, tileSize):
    self.game = game
    # the points that the walkers will move towards (mostly)
    self.goalPoints = self.generatePoints()
    self.walkers = []
    # all the tiles made by the walkers
    self.tiles = {}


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
    reachedPoints = []

    enemyPossibleSpawnPoints = set()

    # used to control how long the walkers will move
    create = True
    # the greater this is the less 'tunnels' youll see. Itll be more blocky and complete
    # I like 20-40 tho (its complete in the center with sections off the sides) (dont go above ~500)
    WALKER_LIMIT = 30
    WALKER_STEP_LIMIT = 100

    # the dimensions in which the tiles are created
    tileDimension = (3, 2)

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
            t = (Tile(self.game, pos, self.game.assets['baseTile'], 'floor', physicsTiles))
            self.tiles[pos] = t
            if random.random() < 0.125:
              enemyPossibleSpawnPoints.add(pos)

        for y in range(tileDimension[1]):
          pos = (walker.pos[0], walker.pos[1] + y)
          # only create new tiles - do not override old tiles.
          if pos not in self.tiles:
            t = (Tile(self.game, pos, self.game.assets['baseTile'], 'floor', physicsTiles))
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
          reachedPoints.append(walker.goalPos)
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

    # now generate enemies.
    enemyClusterCount = 25
    enemyCount = 250

    enemies = ['baseEnemy', 'baseGunEnemy']
    enemyPossibleSpawnPoints = list(enemyPossibleSpawnPoints)

    for i in range(enemyClusterCount):
      cPos = random.choice(enemyPossibleSpawnPoints)
      enemyPossibleSpawnPoints.remove(cPos)

      cPos = list(cPos)
      cPos[0] *= tileSize
      cPos[1] *= tileSize
      for i in range(enemyCount // enemyClusterCount):
        enemyManager.addEnemy(random.choice(enemies), cPos.copy())

    self.autotile(physicsTiles)

  # this will go through the random assortment of tiles and make them follow (pre-determined) rules
  def autotile(self, physicsTiles):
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
        else:
          # create a floor for now, traps will be a bit more complex (THIS WILL PROBABLY REMOVED WHEN FURTHER DEVELOPED)
          tile.changeType('floor', physicsTiles)
