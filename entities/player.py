from entities.damagableEntity import DamagableEntity
from movementHandlers.playerMovement import PlayerMovementHandler
from ui.inventory import Inventory
import pygame


# this will change a lot as the game ages
class Player(DamagableEntity):
  def __init__(self, game, pos, size, animation, gun):
    super().__init__(game, pos, size, animation, 'player', 50, 1.5, 15 + game.assets['player']['hit'].frameDuration * len(game.assets['player']['hit'].frames))
    self.gun = gun
    self.gun.setEntity(self)
    self.shooting = False
    self.movementHandler = PlayerMovementHandler(self.game)
    self.lootDetection = 32 # the range the player can pick up loot.
    self.inventory = Inventory(self.game)

  # im keeping this in for now. This commit is getting HUGE, i need to stop. Im heavily considering making an eventHandler so i can just do my whole event handling system this same way.
  def handleEvent(self, event, data=None):
    '''
    data will be a hasmap
    for example:
    event = 'shooting'
    data = {
      'shooter': <player obj>,
      'projectile': <projectile obj>
    }
    or more accurate:
    event = heal
    data = {
      'player':
    }
    '''
    if (event == 'activeTrigger' and self.inventory.activeItem != None):
      self.inventory.activeItem.apply(data)
    else:
      for item in self.inventory.passiveItems:
        if (item.triggeredBy(event)):
          item.apply(data)

  # these are used for movement stuff (look at the handler for the actual code)
  def addKeyPressed(self, key):
    self.movementHandler.addKeyPressed(key)

  def releaseKey(self, key):
    self.movementHandler.releaseKey(key)

  # shoots our gun towards the mouse
  def shoot(self,):
    self.gun.shoot('enemy')

  def nonOverridingAnimSet(self, movement):
    if movement[0] == 0 and movement[1] == 0:
      self.setAnim('idle')
    else:
      self.setAnim('run')

  def update(self, tilemap, crosshairPos, collision=True, particleManager=None):
    if self.shooting:
      self.shoot()
    self.gun.update(crosshairPos)
    movement = self.movementHandler.getMovement()

    if self.anim == 'hit':
      movement = (0, 0)
      if self.animation.done:
        self.nonOverridingAnimSet(movement)
    else:
      self.nonOverridingAnimSet(movement)

    if self.wasDamaged():
      self.game.screenShake = 20
      movement = (0, 0)
      self.setAnim('hit')

    super().update(tilemap, (movement[0] * self.speed, movement[1] * self.speed), collision, particleManager)

  def render(self,):
    self.gun.render()
    img = pygame.transform.flip(self.animation.img(), self.flip, False)
    self.game.renderNormal(img, self.pos)
