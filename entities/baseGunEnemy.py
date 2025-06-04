from entities.baseEnemy import BaseEnemy
import random

class BaseGunEnemy(BaseEnemy):
  def __init__(self, eventHandler, game, pos, size, sprite, entityType, hp, speed, iFrames, collision, detectionRadius, chasingSteps, movementPauseLength, targetEntity, gun):
    super().__init__(eventHandler, game, pos, size, sprite, entityType, hp, speed, iFrames, collision, detectionRadius,  chasingSteps, movementPauseLength, targetEntity)
    self.gun = gun
    self.gun.setEntity(self,)

  def copy(self,):
    return BaseGunEnemy(self.eventHandler,self.game, self.pos, self.size, self.animation.copy(), self.type, self.maxHp, self.baseSpeed, self.iFrames, self.collision, self.detectionRadius, self.chasingSteps, self.movementPauseLength, self.targetEntity, self.gun.copy())

  def handle(self, event, data):    
    if (super().handle(event, data)):
      return True

  def update(self, tilemap, particleManager):
    p = None
    if self.pos != self.targetPos:
      if self.targetPos[0] < 0:
        p = [self.targetPos[0] - 15, self.targetPos[1]]
      else:
        p = [self.targetPos[0] + 15, self.targetPos[1]]

    self.gun.update(p)

    return super().update(tilemap, particleManager)

  def render(self):
    self.gun.render()
    super().render()

  def aware(self):
    # aim towards the player
    targetPos = self.targetEntity.getRect().center
    self.gun.changeTargetPos((targetPos[0] + random.randint(-8, 8), targetPos[1] + random.randint(-8, 8)))
    super().aware()

  def chase(self):
    # aim at the players
    self.gun.changeTargetPos(self.targetEntity.getRect().center)
    self.eventHandler.dispatch('shoot', data={'sender': self, 'reciever': self.gun, 'type': self.targetEntity.type})
    super().chase()

