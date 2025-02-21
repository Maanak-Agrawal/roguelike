from movementHandlers.angleMovement import AngleMovement
import pygame

class BaseParticle(AngleMovement):
  def __init__(self, game, angle, pos, speed, collision, color=None, timer=5, outlined=False, depth=0, particleType='normal'):
    super().__init__(game, angle, pos, speed, collision)
    self.color = color
    self.timer = timer
    self.outlined = outlined
    self.depth = depth
    self.type = particleType
  
  def update(self, tilemap,):
    self.timer = max(0, self.timer - 0.1)
    return super().update(tilemap,)

class GlowingParticle(BaseParticle):
  def __init__(self, game, angle, pos, speed, collision, color=None, timer=5, outlined=False, glowColor=(0, 0, 60), depth=0):
    super().__init__(game, angle, pos, speed, collision, color, timer, outlined, depth, 'glowing')
    self.glowColor = glowColor
  
