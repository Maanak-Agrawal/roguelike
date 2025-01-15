import pygame
import math

class AngleMovement():
  def __init__(self, game, angle, pos, speed, collision = False):
    self.game = game
    self.angle = angle
    self.pos = list(pos)
    self.speed = speed
    self.collision = collision
    self.collideNormal = [0,0]


  def update(self, tilemap, ):
    velocity = (math.cos(self.angle) * self.speed, math.sin(self.angle) * self.speed)
    self.pos[0] += velocity[0]
    self.pos[1] += velocity[1]

    if self.collision:
      for tile in tilemap.physicsTilesAround(self.pos,):
        tileRect = tile.getRect(tilemap.tileSize)
        if tileRect.collidepoint(self.pos):
          if velocity[0] < 0:
            self.collideNormal[0] = 1       # coming from right
          elif velocity[0] > 0:
            self.collideNormal[0] = -1       # coming from left
          if velocity[1] > 1:
            self.collideNormal[1] = 1       # coming from bottom
          elif velocity[1] < 1:
            self.collideNormal[1] = -1       # coming from top
          # let something know that a collision has occured
          return True

