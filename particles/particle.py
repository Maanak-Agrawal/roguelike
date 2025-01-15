from movementHandlers.angleMovement import AngleMovement
import pygame

class BaseParticle(AngleMovement):
  def __init__(self, game, angle, pos, speed, collision, manager, color=None, timer=5, outlined=False, depth=0, particleType='normal'):
    super().__init__(game, angle, pos, speed, collision)
    self.color = color
    self.timer = timer
    self.manager = manager
    self.outlined = outlined
    self.depth = depth
    self.type = particleType
  
  def update(self, tilemap,):
    self.timer = max(0, self.timer - 0.1)
    return super().update(tilemap,)

  def render(self,):
    surf = self.manager.getCachedSurf(self.color, self.timer, outline=self.outlined)
    self.game.renderNormalSprite(surf, (int(self.pos[0] - surf.get_width() // 2), int(self.pos[1] - surf.get_height() // 2)))
  
class GlowingParticle(BaseParticle):
  def __init__(self, game, angle, pos, speed, collision, manager, color=None, timer=5, outlined=False, glowColor=(0, 0, 60), depth=0):
    super().__init__(game, angle, pos, speed, collision, manager, color, timer, outlined, depth, 'glowing')
    self.glowColor = glowColor
  
  def render(self,):
    surfaces = self.manager.getCachedSurf(self.color, self.timer, outline=self.outlined, glowColor=self.glowColor)
    # unpack it properly. The 1st one is our particle (no glow)
    self.game.renderNormalSprite(surfaces[1], (int(self.pos[0] - surfaces[1].get_width() // 2), int(self.pos[1] - surfaces[1].get_height() // 2)), flags=pygame.BLEND_RGB_ADD)
    self.game.renderNormalSprite(surfaces[0], (int(self.pos[0] - surfaces[0].get_width() // 2), int(self.pos[1] - surfaces[0].get_height() // 2)))

