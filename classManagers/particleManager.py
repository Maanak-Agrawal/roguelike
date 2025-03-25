import pygame, math
from particles.particle import BaseParticle, GlowingParticle
from funcs import *


class ParticleManager:
  def __init__(self, game):
    self.game = game
    self.particles = []

    # 1st -> outlined
    # 2nd -> glowcolor    
    # 3rd -> color
    # 4th -> timer
    # THIS IS FOR PYGAME CIRCLES
    self.cachedParticleSurfaces = {}

  def reset(self,):
    self.particles = []

  def addParticleSurface(self, surface, color, timer, outline, glowColor=None):
    if outline not in self.cachedParticleSurfaces:
      self.cachedParticleSurfaces[outline] = {}
    if glowColor not in self.cachedParticleSurfaces:
      self.cachedParticleSurfaces[outline][glowColor] = {}
    if color not in self.cachedParticleSurfaces[outline][glowColor]:
      self.cachedParticleSurfaces[outline][glowColor][color] = {}

    self.cachedParticleSurfaces[outline][glowColor][color][timer] = surface

  # returns false if there isnt a surface
  def getCachedSurf(self, color, timer, outline=False, glowColor=None):
    if outline in self.cachedParticleSurfaces:
      if glowColor in self.cachedParticleSurfaces[outline]:
        if color in self.cachedParticleSurfaces[outline][glowColor]:
          if timer in self.cachedParticleSurfaces[outline][glowColor][color]:
            return self.cachedParticleSurfaces[outline][glowColor][color][timer]

    return self.createSurf(color, timer, outline, glowColor=glowColor)

  def createSurf(self, color, timer, outline, glowColor=None):
    surf = pygame.Surface((timer * 2, timer * 2), pygame.SRCALPHA)
    if not outline:
      pygame.draw.circle(surf, color, (int(surf.get_width() // 2), int(surf.get_height() // 2)), int(timer))
    else:
      pygame.draw.circle(surf, color, (int(surf.get_width() // 2), int(surf.get_height() // 2)), int(timer), 1)

    if glowColor:
      surf2 = pygame.Surface((timer * 4, timer * 4), pygame.SRCALPHA)
      pygame.draw.circle(surf2, glowColor, (int(surf2.get_width() // 2), int(surf2.get_height() // 2)), int(timer * 2))
      surf2.set_colorkey((0,0,0))
      surf2.convert_alpha()

    surf.set_colorkey((0,0,0))
    surf.convert_alpha()

    if glowColor:
      self.addParticleSurface((surf, surf2), color, timer, outline)
      return (surf, surf2)
    else:
      self.addParticleSurface(surf, color, timer, outline)
      return surf

  def addParticle(self, angle, pos, speed, collision, color, timer, outlined, depth=0):
    self.particles.append(BaseParticle(self.game, angle, pos, speed, collision, color, timer, outlined, depth))

  def addGlowingParticle(self, angle, pos, speed, collision, color, timer, outlined, depth=0, glowColor=(25, 25, 60)):
    self.particles.append(GlowingParticle(self.game, angle, pos, speed, collision, color, timer, outlined, glowColor, depth))

  def update(self, tilemap, renderScroll, surf):
    blendRenders = []
    for particle in self.particles.copy():
      # excecute normal renders as we go (and do all the special ones at the end.)
      if particle.type == 'glowing':
        pSurf = (self.getCachedSurf(particle.color, particle.timer, particle.outlined, particle.glowColor))
        # surf.blit(pSurf[0], (int((particle.pos[0] - pSurf[0].get_width() // 2) - renderScroll[0]), int((particle.pos[1] - pSurf[0].get_height() // 2)) - renderScroll[1]))
        self.game.renderNormalSprite(pSurf[0], particle.pos)
        # blendRenders.append((pSurf[1], (int((particle.pos[0] - pSurf[1].get_width() // 2) - renderScroll[0]), int((particle.pos[1] - pSurf[1].get_height() // 2) - renderScroll[1]))))
        blendRenders.append((pSurf[1], (particle.pos[0] - renderScroll[0], particle.pos[1]  - renderScroll[1])))
      else:
        pSurf = self.getCachedSurf(particle.color, particle.timer, particle.outlined)
        self.game.renderNormalSprite(pSurf, particle.pos)
        # surf.blit(pSurf, (int((particle.pos[0] - pSurf.get_width() // 2) - renderScroll[0]), int((particle.pos[1] - pSurf.get_height() // 2)) - renderScroll[1]))

      if particle.update(tilemap,):
        if particle.depth < 5:
          # create 2 smaller particles that go away from the tile
          normalAngle = math.atan2(particle.collideNormal[1], particle.collideNormal[0])
          angle = reflectedAngle(particle.angle, normalAngle)
          speed = min(1.5, max(1.75, particle.speed * random.random() * 2))
          if particle.type == 'normal':
            self.addParticle(angle * 0.5, particle.pos,  speed, particle.collision, particle.color, particle.timer * random.random() * 1.25, particle.outlined, particle.depth + 1)
            self.addParticle(angle * 1.5, particle.pos, speed, particle.collision, particle.color, particle.timer * random.random() * 1.25, particle.outlined, particle.depth + 1)

          elif particle.type == 'glowing':
            color = (int(particle.color[0] // 1.25), int(particle.color[1] // 1.25), int(particle.color[2] // 1.25),)
            glowColor = (int(particle.glowColor[0] // 1.25), int(particle.glowColor[1] // 1.25), int(particle.glowColor[2] // 1.25),)
            self.addGlowingParticle(angle * 0.5, particle.pos,  speed, particle.collision, color, particle.timer * random.random() * 1.25, particle.outlined, particle.depth + 1, glowColor)
            self.addGlowingParticle(angle * 1.5, particle.pos, speed, particle.collision, color, particle.timer * random.random() * 1.25, particle.outlined, particle.depth + 1, glowColor)

        self.particles.remove(particle)

      elif particle.timer <= 0:
        self.particles.remove(particle)
  
    self.game.fblits(blendRenders, flags=pygame.BLEND_ADD)
