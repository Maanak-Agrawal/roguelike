from entities.physicsEntity import PhysicsEntity
from weapons.baseGun import BaseGun


# in the future this will change to actually just take in a gun object. The guns will have a manager that will store several gun objects (in a dictionary)
# and the game will just grab from the dictionary

# literally just physicsEntity but with a gun updating and rendering
class GunnerEntity(PhysicsEntity):
  def __init__(self, game, pos, entitySize, entitySprite, entityType, gunImage, shootCD, gunManager, projectileManager, projectileImage, projectilePower , projectileSpeed, projectileCollision):
    super().__init__(game, pos, entitySize, entitySprite, entityType)
    self.gun = BaseGun(game, self, gunImage, shootCD, gunManager, projectileManager, projectileImage, projectilePower, projectileSpeed, projectileCollision)
  
  def update(self, tilemap, movement=(0,0), targetPos=None, collision=True,):
    super().update(tilemap,movement, collision, )
    self.gun.update(targetPos)
  
  def render(self,):
    self.gun.render()
    super().render()

