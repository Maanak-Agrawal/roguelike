from entities.damagableEntity import DamagableEntity
from movementHandlers.playerMovement import PlayerMovementHandler
from ui.inventory import Inventory
from particles.projectile import Projectile
import pygame

class Player(DamagableEntity):
  def __init__(self, eventHandler, game, pos, size, animation, gun):
    super().__init__(eventHandler, game, pos, size, animation, 'player', 50, 1.5, 15 + game.assets['player']['hit'].frameDuration * len(game.assets['player']['hit'].frames))
    self.gun = gun
    self.gun.setEntity(self)
    self.shooting = False
    self.movementHandler = PlayerMovementHandler(self.game)
    self.lootDetection = 32 # the range the player can pick up loot.
    self.inventory = Inventory(self.game)

  def handle(self, event, data):
    if (super().handle(event, data)):
      return

    if (event == 'pickup'):
      self.inventory.addItem(data['item'], data['item'].worldPos)
      return True

    if (event == 'shoot'):
      returnData = [None]
      self.eventHandler.dispatch('shoot', data={'sender': self, 'reciever': self.gun, 'return': returnData, 'type': 'enemy'})
      if (returnData[0] == None):
        return True

      for item in self.inventory.passiveItems:
        self.eventHandler.dispatch(event, data = {'sender': self, 'reciever': item, 'proj': returnData[0]}) # in this context, returnData should be a single projectile.

      return True

    if (event == 'COMMAND'):
      print('PLAYER RECIEVED COMMAND EVENT!')
      return True

  # these are used for movement stuff (look at the handler for the actual code)
  def addKeyPressed(self, key):
    self.movementHandler.addKeyPressed(key)

  def releaseKey(self, key):
    self.movementHandler.releaseKey(key)

  def nonOverridingAnimSet(self, movement):
    if movement[0] == 0 and movement[1] == 0:
      self.setAnim('idle')
    else:
      self.setAnim('run')

  def update(self, tilemap, crosshairPos, collision=True, particleManager=None):
    if self.shooting:
      self.eventHandler.dispatch('shoot', data={'sender': self, 'reciever': self})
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
