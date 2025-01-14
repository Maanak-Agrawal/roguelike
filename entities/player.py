from entities.gunnerEntity import GunnerEntity
from movementHandlers.playerMovement import PlayerMovementHandler
import pygame

# this will change a bit
class Player(GunnerEntity):
  def __init__(self, game, pos, entitySize, entitySprite, gunSprite, projectileManager):
    super().__init__(game, pos, entitySize, entitySprite, 'player', gunSprite, projectileManager)
    self.shooting = False
    self.movementHandler = PlayerMovementHandler(self.game)

  # these are used for movement stuff
  def addKeyPressed(self, key):
    self.movementHandler.addKeyPressed(key)
  def releaseKey(self, key):
    self.movementHandler.releaseKey(key)

  def shoot(self, display):
    mousePos = pygame.mouse.get_pos()
    pos = (mousePos[0] - display.get_width() / 2, mousePos[1] - display.get_height() / 2)
    self.gun.shoot(pos)
  
  def update(self, tilemap, display, collision=True, offset=(0,0), surf=None):
    if self.shooting:
      self.shoot(display)
    super().update(tilemap, self.movementHandler.getMovement(), display.get_width(), collision, offset, surf)

  def render(self,):
    self.gun.render()
    self.game.renderShadedSprite(pygame.transform.flip(self.sprite, self.flip, False), self.pos)
