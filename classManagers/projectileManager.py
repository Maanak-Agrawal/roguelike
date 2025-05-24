import pygame
import math
from particles.projectile import Projectile
from droppedScripts.effectProjectile import EffectProjectile
from loot.elementalEffects import Fire
from damage.damageDealer import DamageDealer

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

    self.projectileData = self.getProjectileData()

  def getProjectileData(self, ):
    projectiles = {
      'normal': Projectile(self.game, math.pi, [0, 0], 2, True, 1, 'pierce', self, self.game.assets['redBullet']['small'], 50, 'normal', 1),
      'fireBullet': Projectile(self.game, math.pi, [0, 0], 2, True, 1, 'pierce', self, self.game.assets['redBullet']['small'], 50, 'normal', 1, [Fire(26, None, DamageDealer('fire', 15 / 26))]),
      # 'fireBullet': EffectProjectile(self.game, math.pi, [0, 0], 2, True, 1, 'pierce', self, self.game.assets['redBullet']['small'], 50, 'normal', 1, [Fire(26, None, DamageDealer('fire', 15 / 26))])
    }

    return projectiles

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

  def addProjectile(self, angle, pos, target='player', type='normal', additionalEffects=[]):
    try:
      p = self.projectileData[type].copy()
      p.angle = angle
      p.velocity = [math.cos(angle) * p.speed, math.sin(angle) * p.speed]
      p.pos = pos.copy()
    except: # error handling
      print(f'PROJECTILE {type} DOES NOT EXIST')
      print(f'Data: {self.projectileData}')
      raise IndexError # let the programmer know some error has occured.

    if target == 'player':
      self.playerDamagingProjectiles.append(p)
    elif target == 'enemy':
      self.enemyDamagingProjectiles.append(p)

  def checkDamage(self, projectile, entity):
    eRect = entity.getRect()
    pSurf = projectile.getSurf()
    pos = projectile.getRenderPos()

    return eRect.collidepoint(pos) or eRect.collidepoint((pos[0] + pSurf.get_width(), pos[1] + pSurf.get_height()))

  def update(self, tilemap, enemies, player):
    for projectile in self.enemyDamagingProjectiles.copy():
      killed = False
      projectile.render()
      for enemy in enemies:
        if self.checkDamage(projectile, enemy):
          # only remove the projectile if it doesnt have piercing
          projectile.hit(enemy)
          if projectile.piercing:
            projectile.piercing -= 1
          else:
            self.enemyDamagingProjectiles.remove(projectile)
            killed = True
            break
          
      if killed:
        continue
      if projectile.update(tilemap,):
        self.enemyDamagingProjectiles.remove(projectile)
        continue

    for projectile in self.playerDamagingProjectiles.copy():
      projectile.render()
      if self.checkDamage(projectile, player):
        projectile.hit(player)
        if projectile.piercing:
          projectile.piercing -= 1
        else:
          self.playerDamagingProjectiles.remove(projectile)
          continue
      if projectile.update(tilemap,):
        self.playerDamagingProjectiles.remove(projectile)
        continue
