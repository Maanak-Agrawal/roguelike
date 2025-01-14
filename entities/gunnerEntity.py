from entities.physicsEntity import PhysicsEntity
from weapons.baseGun import BaseGun

class GunnerEntity(PhysicsEntity):
  def __init__(self, game, pos, entitySize, entitySprite, entityType, gunSprite, projectileManager):
    super().__init__(game, pos, entitySize, entitySprite, entityType)
    self.gun = BaseGun(game, gunSprite, self, 3, projectileManager)
  
  def update(self, tilemap, movement=(0,0),  displayWidth=(360), collision=True, offset=(0,0), surf=None):
    super().update(tilemap,movement, collision, offset, surf)
    self.gun.update(displayWidth)
  
  def render(self,):
    self.gun.render()
    super().render()

