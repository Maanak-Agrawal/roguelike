import pygame
import math
from particles.projectile import Projectile
from effects.fire import Fire
from damage.damageDealer import DamageDealer
from misc.element import Element

# inherits from Element to help clean up code (other managers really only mess with the class they manage, this interacts with everything.)
# updates and renders projectiles, while also handling their interaction with the outside world.
class ProjectileManager(Element):
  def __init__(self, eventHandler, game):
    super().__init__(eventHandler)
    self.game = game
    self.projectiles = [
      [], # player
      []  # enemy
    ]
    # double dict.
    # 1 -> base image
    # 2 -> rotation (degrees)
    # Leads to a surface
    self.cachedImages = {}

    self.projectileData = self.getProjectileData()

  def getProjectileData(self):
    projectiles = {
      'normal': Projectile(self.eventHandler, self.game, math.pi, [0, 0], 2, True, 1, 'pierce', self, self.game.assets['redBullet']['small'], 50, 'normal', 1),
      'fireBullet': Projectile(self.eventHandler, self.game, math.pi, [0, 0], 2, True, 1, 'pierce', self, self.game.assets['redBullet']['small'], 50, 'normal', 1, [Fire(self.eventHandler, 26, None, DamageDealer('fire', 15 / 26))]),
    }


    return projectiles

  def reset(self,):
    self.projectiles = [
      [],
      []
    ]

  def handle(self, event, data):
    if (event == 'dead'):
      if (data['projectile'] in self.projectiles[0]):
        self.projectiles[0].remove(data['projectile'])
      else:
        self.projectiles[1].remove(data['projectile'])

    if (event == 'add'):
      proj = self.addProjectile(data['angle'], data['pos'], data['targetType'], data['type'])
      if (data['return']):
        data['return'][0] = proj # IMAGINE IF POINTERS EXISTED!!! (wish i made this in C)

  # 3 FUNCTIONS TO CACHE ROTATED IMAGES FOR PROJECTILES
  def getCachedSurface(self, baseImage, rotation):
    if baseImage in self.cachedImages:
      if rotation in self.cachedImages[baseImage]:
        return self.cachedImages[baseImage][rotation]

    return self.createSurface(baseImage, rotation)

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

  # ACTUAL INTERACTION WITH WORLD
  def addProjectile(self, angle, pos, target='player', type='normal'):
    p = self.projectileData[type].copy()
    p.angle = angle
    p.velocity = [math.cos(angle) * p.speed, math.sin(angle) * p.speed]
    p.pos = pos.copy()

    if target == 'player':
      self.projectiles[0].append(p)
    elif target == 'enemy':
      self.projectiles[1].append(p)    
    return p

  def update(self, tilemap, enemies, player):
    for projectile in self.projectiles[0].copy():
      killed = False
      projectile.render()
      projectile.update(tilemap,)

      if projectile.entityCol(player):
        self.eventHandler.dispatch('hit', data={'sender': self, 'reciever': projectile, 'entity': player})
        if not projectile.piercing:
          self.projectiles[0].remove(projectile)
          continue

    for projectile in self.projectiles[1].copy():
      killed = False
      projectile.render()
      for enemy in enemies:
        if projectile.entityCol(enemy):
          # only remove the projectile if it doesnt have piercing
          self.eventHandler.dispatch('hit', data={'sender': self,'reciever':projectile, 'entity': enemy})
          if not projectile.piercing:
            self.projectiles[1].remove(projectile)
            killed = True
            break

      if killed:
        continue

      projectile.update(tilemap,)


