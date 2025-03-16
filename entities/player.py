from entities.physicsEntity import PhysicsEntity
from movementHandlers.playerMovement import PlayerMovementHandler
import pygame

# this will change a lot as the game ages
class Player(PhysicsEntity):
  def __init__(self, game, pos, entitySize, entitySprite, gun):
    super().__init__(game, pos, entitySize, entitySprite, 'player',)
    self.gun = gun
    self.gun.setEntity(self)
    self.shooting = False
    self.movementHandler = PlayerMovementHandler(self.game)
    self.hp = 50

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
  def update(self, tilemap, crosshairPos, collision=True,):
    if self.shooting:
      self.shoot()
    self.gun.update(crosshairPos)
    super().update(tilemap, self.movementHandler.getMovement(), collision)

  # renders the gun and then the player. BUT using a shadedSprite render, not a normalSprite render
  def render(self,):
    self.gun.render()
    img = pygame.transform.flip(self.sprite, self.flip, False)
    self.game.renderShadedSprite(img, self.pos)
