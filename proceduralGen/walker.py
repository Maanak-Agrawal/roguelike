from tileStuff.tile import *
import pygame
import random

# ALL COORDINATES ARE IN TILE COORDINATES!
class Walker():
  def __init__(self, pos, goalPos, limitSteps=False):
    self.pos = list(pos)
    self.goalPos = goalPos

    # some walkers will only move a certain amount of times
    self.limitedSteps = limitSteps
    self.stepsTaken = 0

    # heuristic to give order to the map
    self.weights = self.calculateWeights()

    # will act as velocity (kinda)
    self.direction = []
    # the direction the walker wants to move, used so that the map has some order to it.
    self.goalDirection = self.getGoalDirection()

  # used to help the walkers determine where they want to go.
  def getGoalDirection(self,):
    # default to move in no direction on the axes
    goalDirection = [None, None]
    if self.goalPos[0] < self.pos[0]:
      goalDirection[0] = -1
    elif self.goalPos[0] > self.pos[0]:
      goalDirection[0] = 1    

    if self.goalPos[1] > self.pos[1]:
      goalDirection[1] = 1
    elif self.goalPos[1] < self.pos[1]:
      goalDirection[1] = -1

    return goalDirection

  # this will calculate heuristics for the walkers.
  def calculateWeights(self,):
    # uses math graph (left -> -1, right -> 1, up -> 1, down -> -1)
    goalDirection = self.getGoalDirection()
    # default to 2 (you can only move in 1 direction on each axis, left or right, up or down)
    numZeros = 2
    # convert goal direction from integers to strings (as desired)
    if goalDirection[0] == -1:
      goalDirection[0] = 'left'
    elif goalDirection[0] == 1:
      goalDirection[0] = 'right'
    else:
      # we dont want to move on the x axis
      numZeros += 1
      goalDirection[0] = 'None'      

    if goalDirection[1] == -1:
      goalDirection[1] = 'up'
    elif goalDirection[1] == 1:
      goalDirection[1] = 'down'
    else:
      # we dont want to move on the y axis
      numZeros += 1
      goalDirection[1] = 'None'      

    # we want to equally disperse 100 over the 4 directions.
    remainingWeight = 100    
    # 4 directions stored in a dictionary
    weights = {
      'left': 0,
      'right': 0,
      'up': 0,
      'down': 0,
    }

    # This can change. Keep it > 25 and < 45 (50 would always pick desired direction, 25 would be the same as having no heuristic)
    # less then 25 would be the opposite of what we want, itd move away from the goal more often. This would be detrimental,
    # the algorithm using the walkers would run for way to long
    heuristicValue = 30
    # this will set the weights for our heuristic.
    if goalDirection[0] != 'None':
      weights[goalDirection[0]] = heuristicValue
      remainingWeight -= heuristicValue    
    if goalDirection[1] != 'None':
      weights[goalDirection[1]] = heuristicValue
      remainingWeight -= heuristicValue
    # now distribute the remaining weight equally (using numZeros)
    for key, weight in weights.items():
      if weight == 0:
        weights[key] = remainingWeight / numZeros

    return weights

  # this function will move us in a direction
  def update(self,):
    # find our heuristics (from our current position)
    self.goalDirection = self.getGoalDirection()
    self.weights = self.calculateWeights()
    # reset direction
    self.direction = [0, 0]
    decidedDirection = int(random.random() * 100) # gets a random number 0-99
    # compare the decidedDirection with our weights, and then set our direction
    if decidedDirection <= self.weights['left']: 
      # move left
      self.direction[0] = -1
    elif decidedDirection <= self.weights['left'] + self.weights['right']:
      # move right
      self.direction[0] = 1
    elif decidedDirection <= self.weights['left'] + self.weights['right'] + self.weights['up']:
      # move up
      self.direction[1] = -1
    else:
      # move down
      self.direction[1] = 1

    # move now
    self.pos[0] += self.direction[0]
    self.pos[1] += self.direction[1]
    # incrament limitedSteps if we want to.
    if self.limitedSteps:
      self.stepsTaken += 1

    # now check if we moved in the correct direction
    if self.direction[0] != self.goalDirection[0] or self.direction[1] != self.goalDirection[1]:
      # return true so that the algorithm can do sometjing with it
      return True
    return False

  def atGoalPoint(self,):
    return tuple(self.pos) == self.goalPos

