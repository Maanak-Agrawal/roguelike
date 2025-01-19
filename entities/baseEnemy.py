import pygame
from funcs import *

from entities.physicsEntity import PhysicsEntity

class BaseEnemy(PhysicsEntity):
  def __init__(self, game, pos, size, sprite, entityType, collision, tileSize, detectionRadius, speed, chasingSteps, chaseCD):
    super().__init__(game, pos, size, sprite, entityType)


    self.detectionRadius = detectionRadius * tileSize
    self.speed = speed

    # how long the enemy will chase the player for
    self.chasingSteps = chasingSteps
    self.remainingSteps = 0

    self.chaseCD = chaseCD
    self.remainingChaseCD = 0

    self.collision = collision

  # heres our raycast function:
  def raycast(self, playerPos, tilemap):
    RAYCAST_STEPS = 60
    raycastVelocity = [(playerPos[0] - self.pos[0]) / RAYCAST_STEPS, (playerPos[1] - self.pos[1]) / RAYCAST_STEPS]

    pos = [self.pos[0], self.pos[1]]
    playerTile = tilemap.tileAt(playerPos)

    for i in range(RAYCAST_STEPS):
      pos[0] += raycastVelocity[0]
      pos[1] += raycastVelocity[1]
      loc = (math.floor(pos[0] / tilemap.tileSize), math.floor(pos[1] / tilemap.tileSize))
      if loc in tilemap.tiles:
        # here we have the actual raycasting functionality:
        tile = tilemap.tiles[loc]
        if tile.solid:
          return False # we have LOS
        elif tile == playerTile:
          return True # we dont have LOS

    
    return False # no LOS

  # once the player enters a certain radius around the enemy we can start raycasting
  def playerInRadius(self, playerPos):
    if getDistance(self.pos, playerPos) <= self.detectionRadius:
      return True

    return False

  def moveToPlayer(self, playerPos):
    angle = math.atan2(playerPos[1] - self.pos[1], playerPos[0] - self.pos[0])
    vel = (math.cos(angle) * self.speed, math.sin(angle) * self.speed)

    vel = (
      max(1, abs(vel[0])) * (1 if vel[0] > 0 else -1),
      max(1, abs(vel[1])) * (1 if vel[1] > 0 else -1)
    )
    return vel

  def update(self, tilemap, player=None):
    movement = (0,0)
    if self.remainingSteps > 0:
      movement = self.moveToPlayer(player.pos)      
      self.remainingSteps -= 1
      self.remainingChaseCD = self.chaseCD
    elif self.playerInRadius(player.pos) and self.remainingChaseCD <= 0:
      if self.raycast(player.pos, tilemap):
        self.remainingSteps = self.chasingSteps
        movement = self.moveToPlayer(player.pos)
    else:
      self.remainingChaseCD = max(0, self.remainingChaseCD - 1)

    super().update(tilemap, movement, self.collision)

