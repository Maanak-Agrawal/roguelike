from entities.baseEnemy import BaseEnemy
from entities.baseGunEnemy import BaseGunEnemy

from weapons.baseGun import BaseGun

# handles placing and updating enemies, along with storing enemy data.
class EnemyManager:
  def __init__(self, eventHandler, game):
    self.game = game
    self.enemies = []
    self.enemyData = self.getEnemyData(eventHandler)

  def getEnemyData(self, eventHandler):
    enemyData = {
      'baseEnemy': BaseEnemy(eventHandler, self.game, (0 , 0), self.game.assets['mage']['run'].img().get_size(), self.game.assets['mage']['run'].copy(), 'mage', 10, 1, 4, True, 4 * self.game.tilemap.tileSize, 180, 30, self.game.player),
      'baseGunEnemy': BaseGunEnemy(eventHandler, self.game, (0 , 0), self.game.assets['skeleton']['idle'].img().get_size(), self.game.assets['skeleton']['idle'].copy(), 'skeleton', 10, 1, 4, True, 4 * self.game.tilemap.tileSize, 180, 30, self.game.player, BaseGun(eventHandler, self.game, self.game.assets['gun']['pistol'], 110, self.game.gunManager, self.game.projectileManager, 'normal')),
    }

    return enemyData

  def reset(self,):
    self.enemies = []

  def addEnemy(self, enemyID, pos):
    self.enemies.append(self.enemyData[enemyID].copy())
    self.enemies[len(self.enemies) - 1].pos = list(pos)
    self.enemies[len(self.enemies) - 1].startPos = pos

  def update(self, tilemap, particleManager, offset, screenWidth, screenHeight,):
    tileSize = tilemap.tileSize
    for enemy in self.enemies.copy():
      pos = (enemy.pos[0] // tileSize, enemy.pos[1] // tileSize)
      if (pos[0] >= (offset[0] // tileSize) and pos[1] >= (offset[1] // tileSize) and pos[0] <= (offset[0] + screenWidth) // tileSize + 1 and pos[1] <= (offset[1] + screenHeight) // tileSize + 1):
        enemy.render()

      if enemy.update(tilemap, particleManager):
        self.enemies.remove(enemy)
