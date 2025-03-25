from entities.baseEnemy import BaseEnemy
from entities.baseGunEnemy import BaseGunEnemy

from weapons.baseGun import BaseGun

# helps clean up code A LOT
class EnemyManager:
  def __init__(self, game):
    self.game = game
    self.enemies = []
    self.enemyData = self.getEnemyData()

  def getEnemyData(self,):
    enemyData = {
      'baseEnemy': BaseEnemy(self.game, (0 , 0), self.game.assets['mage']['run'].img().get_size(), self.game.assets['mage']['run'].copy(), 'mage', 10, 0.5, 4, True, 4 * self.game.tilemap.tileSize, 180, 30, self.game.player),
      'baseGunEnemy': BaseGunEnemy(self.game, (0 , 0), self.game.assets['mage']['run'].img().get_size(), self.game.assets['mage']['run'].copy(), 'mage', 10, 0.5, 4, True, 4 * self.game.tilemap.tileSize, 180, 30, self.game.player, BaseGun(self.game, self.game.assets['gun']['pistol'], 110, self.game.gunManager, self.game.projectileManager, 'normal')),
    }

    return enemyData

  def reset(self,):
    self.enemies = []

  def addEnemy(self, enemyID, pos):
    try:
      self.enemies.append(self.enemyData[enemyID].copy())
      self.enemies[len(self.enemies) - 1].pos = list(pos)
      self.enemies[len(self.enemies) - 1].startPos = pos
    except:
      print('ENEMY ID ' + enemyID + ' DOES NOT EXIST!!!')

  def update(self, tilemap, particleManager, offset, screenWidth, screenHeight,):
    tileSize = tilemap.tileSize
    for enemy in self.enemies.copy():
      pos = (enemy.pos[0] // tileSize, enemy.pos[1] // tileSize)
      if not (pos[0] >= (offset[0] // tileSize) and pos[1] >= (offset[1] // tileSize) and pos[0] <= (offset[0] + screenWidth) // tileSize + 1 and pos[1] <= (offset[1] + screenHeight) // tileSize + 1):
        continue
      else:
        enemy.render()

      if enemy.update(tilemap, particleManager):
        self.enemies.remove(enemy)
