import pygame

# handles gun images (rotating, and storing)
class GunCache:
  def __init__(self, game):
    self.game = game
    # this will lead to a rotated version of base images
    # 1) Base image 2) rotation degrees
    self.cachedRotatedImages = {}

    # in the future we will put lots of premade data into here, it will contain all the guns attributes (and the projectiles attributes too)
    self.gunData = {}

  def addCachedSurf(self, surf, baseImage, rotation):
    if baseImage not in self.cachedRotatedImages:
      self.cachedRotatedImages[baseImage] = {}
    self.cachedRotatedImages[baseImage][rotation] = surf
  
  def createSurf(self, baseImage, rotation):
    # this will apply the rotation
    surf = pygame.transform.rotate(baseImage, rotation).convert()
    surf.set_colorkey((0, 0, 0))
    self.addCachedSurf(surf, baseImage, rotation)
    return surf

  def getCachedSurf(self, baseImage, rotation):
    if baseImage in self.cachedRotatedImages:
      if rotation in self.cachedRotatedImages[baseImage]:
        return self.cachedRotatedImages[baseImage][rotation]
    
    return self.createSurf(baseImage, rotation)

