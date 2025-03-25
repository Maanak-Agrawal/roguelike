import math
import pygame

# moves using trigonometric functions
class AngleMovement():
  def __init__(self, game, angle, pos, speed, collision = False):
    self.game = game
    # the angle that we will move using
    self.angle = angle
    self.pos = list(pos)
    self.speed = speed
    # used for collisions and actually moving
    self.velocity = (math.cos(self.angle) * self.speed, math.sin(self.angle) * self.speed)
    self.collision = collision

    # helps support some cool physics (like reflections)
    self.collideNormal = [0,0]

  def getRenderPos(self,):
    return self.pos

  def getSurf(self,):
    pass

  def update(self, tilemap, ):
    # move by velocity
    self.pos[0] += self.velocity[0]
    self.pos[1] += self.velocity[1]

    # check for collisions
    if self.collision:
      pos = self.getRenderPos()
      rect = pygame.Rect(self.pos, self.getSurf().get_size())
      for tile in tilemap.physicsTilesAround(pos):
        tileRect = tile.getRect(tilemap.tileSize)
        # check if the rectangle collides with a point (big optimization when compared to rect to rect collision)
        if tileRect.colliderect(rect):
          if self.velocity[0] < 0:
            self.collideNormal[0] = 1       # we move to the left and collide to the right
          elif self.velocity[0] > 0:
            self.collideNormal[0] = -1      # we moving to the right and collided to the left
          if self.velocity[1] > 1:
            self.collideNormal[1] = 1       # we moving up and collided to the bottom
          elif self.velocity[1] < 1:
            self.collideNormal[1] = -1       # we moving down and collided to the top

          # let something know that a collision has occured (some class handler for particles/projectiles usually)
          return True

