from funcs import *
import pygame
import math

# NEEDS REFACTORING. TO MUCH PLAYER (specific) SUPPORT, NOT ENOUGH GENERAL SUPPORT

class BaseGun:
  def __init__(self, game, img, entity, power, projectileManager, shootCD=5, speed=6):
    self.game = game
    self.projectilePower = power
    self.shootCD = shootCD
    self.projectileSpeed = speed

    self.image = img

    # this is the entity that the gun belongs to
    self.entity = entity
    self.pos = [entity.pos[0], entity.pos[1]]

    self.projectileManager = projectileManager

  def getRenderPos(self, image):
    return ((self.pos[0] - image.get_width() // 2), self.pos[1] - image.get_height() // 2)

  def shoot(self, targetPos):
    if self.shootCD <= 0:
      pos = self.getRenderPos(self.getImage())
      angle = getAngle((pos[0] - self.game.scroll[0], pos[1] - self.game.scroll[1]), targetPos)
      self.projectileManager.addProjectile(angle, self.projectileSpeed, pos, True, self.projectilePower, self.game.assets['baseProjectile'])
      self.shootCD = 5

  def update(self, displayWidth=360,):
    # will smoothly move the gun to the player
    mousePos = pygame.mouse.get_pos()
    if mousePos[0] > displayWidth:
      flip = 1
    else:
      flip = -1
    
    offset = 12* flip

    self.pos[0] += (self.entity.getRect().centerx - self.pos[0] + offset) / 4
    self.pos[1] += (self.entity.getRect().y - self.pos[1]) / 4

    self.shootCD = max(0, self.shootCD - 1)

  def getImage(self,):
    # get our image
    image = self.image

    if self.entity.type == 'player':
      # image = rotateImage(image, self.pos, list(pygame.mouse.get_pos()), self.game.display, self.game.scroll, False)
      pos = list(pygame.mouse.get_pos())
      pos[0] -= self.game.display.get_width() / 2
      pos[1] -= self.game.display.get_height() / 2
      # angle = ((getAngle((self.pos[0]-self.game.scroll[0], self.pos[1]-self.game.scroll[1]), pos) * -180) / math.pi) 

      angle = getAngle((self.pos[0]-self.game.scroll[0], self.pos[1]-self.game.scroll[1]), pos)
      angle *= 1 if angle < 0 else math.pi // -2

      angle = radianToDegree(angle)

      image = pygame.transform.rotate(image, angle)
      image.convert_alpha()

    return image

  def render(self):
    image = self.getImage()
    self.game.renderNormalSprite(image, self.getRenderPos(image),)



