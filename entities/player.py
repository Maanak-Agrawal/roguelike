from entities.damagableEntity import DamagableEntity
from movementHandlers.playerMovement import PlayerMovementHandler
import pygame

# UNDERGOING CHANGES CURRENTLY

# this will change a lot as the game ages
class Player(DamagableEntity):
  def __init__(self, game, pos, size, sprite, gun):
    super().__init__(game, pos, size, sprite, 'player', 50, 1.5)
    self.gun = gun
    self.gun.setEntity(self)
    self.shooting = False
    self.movementHandler = PlayerMovementHandler(self.game)
    self.lootDetection = 32 # the range the player can pick up loot.

  # these are used for movement stuff (look at the handler for the actual code)
  def addKeyPressed(self, key):
    self.movementHandler.addKeyPressed(key)

  def releaseKey(self, key):
    self.movementHandler.releaseKey(key)

  # shoots our gun towards the mouse
  def shoot(self,):
    self.gun.shoot('enemy')
  
  # calls GunnerEntity update and shoots if we should be
  def update(self, tilemap, crosshairPos, collision=True, particleManager=None):
    if self.shooting:
      self.shoot()
    self.gun.update(crosshairPos)
    movement = self.movementHandler.getMovement()
    super().update(tilemap, (movement[0] * self.speed, movement[1] * self.speed), collision, particleManager)

  # renders the gun and then the player. BUT using a shadedSprite render, not a normalSprite render
  def render(self,):
    self.gun.render()
    img = pygame.transform.flip(self.sprite, self.flip, False)
    self.game.renderShadedSprite(img, self.pos)
