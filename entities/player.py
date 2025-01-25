from entities.gunnerEntity import GunnerEntity
from movementHandlers.playerMovement import PlayerMovementHandler
import pygame

# this will change a lot as the game ages
class Player(GunnerEntity):
  def __init__(self, game, pos, entitySize, entitySprite, gunSprite, projectileManager):
    super().__init__(game, pos, entitySize, entitySprite, 'player', gunSprite, projectileManager)
    self.shooting = False
    self.movementHandler = PlayerMovementHandler(self.game)

  # these are used for movement stuff (look at the handler for the actual code)
  def addKeyPressed(self, key):
    self.movementHandler.addKeyPressed(key)
  def releaseKey(self, key):
    self.movementHandler.releaseKey(key)

  # shoots our gun towards the mouse
  def shoot(self, display):
    mousePos = pygame.mouse.get_pos()
    pos = (mousePos[0] - display.get_width() / 2, mousePos[1] - display.get_height() / 2)
    self.gun.shoot(pos)
  
  # calls GunnerEntity update and shoots if we should be
  def update(self, tilemap, display, collision=True,):
    if self.shooting:
      self.shoot(display)
    super().update(tilemap, self.movementHandler.getMovement(), display.get_width(), collision,)

  # renders the gun and then the player. BUT using a shadedSprite render, not a normalSprite render
  def render(self,):
    self.gun.render()
    img = pygame.transform.flip(self.sprite, self.flip, False)
    self.game.renderShadedSprite(img, self.pos)
