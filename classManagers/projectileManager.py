import pygame
from particles.projectile import Projectile

class ProjectileManager:
  def __init__(self, game):
    self.game = game
    self.projectiles = []
    # double dict.
    # 1 -> base image
    # 2 -> rotation (degrees)
    # Leads to a surface
    self.cachedImages = {}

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

  def addProjectile(self, angle, speed, pos, collision, power, image):
    self.projectiles.append(Projectile(self.game, angle, pos, speed, collision, power, self, image))

  def update(self, tilemap,):
    for projectile in self.projectiles.copy():
      projectile.render()
      if projectile.update(tilemap,):
        self.projectiles.remove(projectile)
      elif projectile.timer <= 0:
        self.projectiles.remove(projectile)

