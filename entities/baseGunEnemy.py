from entities.baseEnemy import BaseEnemy
from weapons.baseGun import BaseGun

import random

class BaseGunEnemy(BaseEnemy):
  def __init__(self, game, pos, size, sprite, entityType, collision, detectionRadius, speed, chasingSteps, movementPauseLength, health, targetEntity, gun):
    super().__init__(game, pos, size, sprite, entityType, collision, detectionRadius, speed, chasingSteps, movementPauseLength, health, targetEntity)
    self.gun = gun
    self.gun.setEntity(self,)

  def update(self, tilemap, particleManager):
    p = None
    if self.pos != self.targetPos:
      if self.targetPos[0] < 0:
        p = [self.targetPos[0] - 15, self.targetPos[1]]
      else:
        p = [self.targetPos[0] + 15, self.targetPos[1]]

    self.gun.update(p)

    return super().update(tilemap, particleManager)

  def render(self,):
    self.gun.render()
    super().render()

  def aware(self, ):
    # aim towards the player
    targetPos = self.targetEntity.getRect().center
    self.gun.changeTargetPos((targetPos[0] + random.randint(-8, 8), targetPos[1] + random.randint(-8, 8)))
    super().aware()

  def chase(self, ):
    # aim at the player
    self.gun.changeTargetPos(self.targetEntity.getRect().center)
    self.gun.shoot(self.targetEntity.type)
    super().chase()

