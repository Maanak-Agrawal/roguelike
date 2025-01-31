from entities.gunnerEntity import GunnerEntity
from movementHandlers.playerMovement import PlayerMovementHandler
import pygame

# this will change a lot as the game ages
class Player(GunnerEntity):
  def __init__(self, game, pos, entitySize, entitySprite, gunImage, gunManager, projectileManager):
    super().__init__(game, pos, entitySize, entitySprite, 'player', gunImage, 4, gunManager, projectileManager, game.assets['baseProjectile'], 1, 2, True)
    self.shooting = False
    self.movementHandler = PlayerMovementHandler(self.game)

  # these are used for movement stuff (look at the handler for the actual code)
  def addKeyPressed(self, key):
    self.movementHandler.addKeyPressed(key)
  def releaseKey(self, key):
    self.movementHandler.releaseKey(key)

  # shoots our gun towards the mouse
  def shoot(self, crosshairPos, offset):
    self.gun.shoot(crosshairPos, offset)
  
  # calls GunnerEntity update and shoots if we should be
  def update(self, tilemap, offset, crosshairPos, collision=True,):
    if self.shooting:
      self.shoot(crosshairPos, offset)
    super().update(tilemap, self.movementHandler.getMovement(), crosshairPos,collision)

  # renders the gun and then the player. BUT using a shadedSprite render, not a normalSprite render
  def render(self,):
    self.gun.render()
    img = pygame.transform.flip(self.sprite, self.flip, False)
    self.game.renderShadedSprite(img, self.pos)
