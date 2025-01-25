import pygame
from funcs import *

class BaseGun:
  def __init__(self, game, image, entity, power, speed, shootCD, projectileManager):
    self.game = game
    self.baseImage = image
    self.entity = entity
    self.power = power
    self.bulletSpeed = speed
    self.shootCD = shootCD
    self.projectileManager = projectileManager
