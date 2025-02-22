import pygame
import random
from funcs import *
from particles.projectile import Projectile

class ProjectileManager:
  def __init__(self, game):
    self.game = game
    self.playerDamagingProjectiles = []
    self.enemyDamagingProjectiles = []
    # double dict.
    # 1 -> base image
    # 2 -> rotation (degrees)
    # Leads to a surface
    self.cachedImages = {}

  def reset(self,):
    self.enemyDamagingProjectiles = []
    self.playerDamagingProjectiles = []

  # will return a surface. (makes one if not in cache already)
  def getCachedSurface(self, baseImage, rotation):
    if baseImage in self.cachedImages:
      if rotation in self.cachedImages[baseImage]:
        return self.cachedImages[baseImage][rotation]

    return self.createSurface(baseImage, rotation)

  # assumes that baseImage is a surface
  def createSurface(self, baseImage, rotation):
    size = baseImage.get_size()
    surf = pygame.Surface((size[0], size[1] ))
    # now rotate the base image and draw it onto the surface
    rotatedImage = pygame.transform.scale(pygame.transform.rotate(baseImage, rotation), (surf.get_size()))


    # blit this onto the surface
    surf.blit(rotatedImage, (0,0))
    surf.set_colorkey((0,0,0))
    surf.convert_alpha()

    self.addSurface(surf, baseImage, rotation)

    return surf

  def addSurface(self, surface, baseImage, rotation):
    if baseImage not in self.cachedImages:
      self.cachedImages[baseImage] = {}
    if rotation not in self.cachedImages[baseImage]:
      self.cachedImages[baseImage][rotation] = {}
    
    self.cachedImages[baseImage][rotation] = surface

  def addProjectile(self, angle, speed, pos, collision, power, image, target='player'):
    if target == 'player':
      self.playerDamagingProjectiles.append(Projectile(self.game, angle, pos, speed, collision, power, self, image))
    elif target == 'enemy':
      self.enemyDamagingProjectiles.append(Projectile(self.game, angle, pos, speed, collision, power, self, image))

  def checkDamage(self, projectile, entity, particleManager):
    eRect = entity.getRect()
    pSurf = projectile.getSurface()
    pos = projectile.getRenderPos()
    if eRect.collidepoint(pos) or eRect.collidepoint((pos[0] + pSurf.get_width(), pos[1] + pSurf.get_height())):
      entity.health -= projectile.power
      for i in range(random.randint(2, 5)):
        c = random.randint(75, 255)
        particleManager.addParticle(randomAngle(), pos, random.random() * 4, False, (c, c, c), random.random() * 6, random.random() < 0.25)
      return True

    return False

  def update(self, tilemap, enemies, player, particleManager):
    for projectile in self.enemyDamagingProjectiles.copy():
      killed = False
      projectile.render()
      for enemy in enemies:
        if self.checkDamage(projectile, enemy, particleManager):
          self.enemyDamagingProjectiles.remove(projectile)
          killed = True
          break
          
      if killed:
        continue

      if projectile.update(tilemap,):
        self.enemyDamagingProjectiles.remove(projectile)
        continue

      if projectile.timer <= 0:
        self.enemyDamagingProjectiles.remove(projectile)
        continue

    for projectile in self.playerDamagingProjectiles.copy():
      projectile.render()
      if self.checkDamage(projectile, player, particleManager):
        self.playerDamagingProjectiles.remove(projectile)
        continue
      if projectile.update(tilemap,):
        self.playerDamagingProjectiles.remove(projectile)
        continue
      if projectile.timer <= 0:
        self.playerDamagingProjectiles.remove(projectile)
        continue

