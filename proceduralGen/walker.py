from tileStuff.tile import *
import pygame
import random

# ALL COORDINATES ARE IN TILE COORDINATES!
class Walker():
  def __init__(self, pos, goalPos, limitSteps=False):
    self.pos = pos
    self.goalPos = goalPos

    self.limitedSteps = limitSteps
    self.stepsTaken = 0

    self.weights = self.calculateWeights()
    # will act as velocity (kinda)
    self.direction = []
    self.goalDirection = self.getGoalDirection()

  def getGoalDirection(self,):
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

  def calculateWeights(self,):
    # math graph (left -> -1, right -> 1, up -> 1, down -> -1)
    goalDirection = self.getGoalDirection()
    numZeros = 2
    if goalDirection[0] == -1:
      goalDirection[0] = 'left'
    elif goalDirection[0] == 1:
      goalDirection[0] = 'right'      
    else:
      numZeros += 1
      goalDirection[0] = 'None'      

    if goalDirection[1] == -1:
      goalDirection[1] = 'up'
    elif goalDirection[1] == 1:
      goalDirection[1] = 'down'
    else:
      numZeros += 1
      goalDirection[1] = 'None'      

    remainingWeight = 100    
    weights = {
      'left': 0,
      'right': 0,
      'up': 0,
      'down': 0,
    }

    # This can change. Keep it > 25 and < 45 (50 would always pick desired direction, 25 would be the same as having no heuristic)
    # less then 25 would be the opposite of what we want, itd move away from the goal more often
    heuristicValue = 40
    if goalDirection[0] != 'None':
      weights[goalDirection[0]] = heuristicValue
      remainingWeight -= heuristicValue    
    if goalDirection[1] != 'None':
      weights[goalDirection[1]] = heuristicValue
      remainingWeight -= heuristicValue
    # now distribute the remaining weight equally
    # now distribute by numZeros
    for key, weight in weights.items():
      if weight == 0:
        weights[key] = remainingWeight / numZeros

    return weights

  # this function will basically move us in a direction
  def update(self,):
    self.goalDirection = self.getGoalDirection()
    self.weights = self.calculateWeights()
    self.direction = [0, 0]
    decidedDirection = int(random.random() * 100) # gets a random number 0-99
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
    if self.limitedSteps:
      self.stepsTaken += 1

    # now check if that direction is 'right'
    if self.direction[0] != self.goalDirection[0] or self.direction[1] != self.goalDirection[1]:
      # return true so that the algorithm knows to duplicate
      return True
    return False

  def atGoalPoint(self,):
    return tuple(self.pos) == self.goalPos

