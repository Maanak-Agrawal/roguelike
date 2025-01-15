import pygame

from entities.physicsEntity import PhysicsEntity

class BaseEnemy(PhysicsEntity):
  def __init__(self, game, pos, size, sprite, entityType):
    super().__init__(game, pos, size, sprite, entityType)

  # how i want to handle movement:
  # If player is in a certain radius 'detectRadius'
  #   then we can run pathfinding
  # else: we can just move around randomly 'patrolling'

  # Pathfinding will run, shoot out a bunch of directions, we can ignore them all but the last one
