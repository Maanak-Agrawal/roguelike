# This is the thing you paste into the terminal if you want to see it
import pygame, sys
from funcs import *

from entities.player import Player
from entities.baseEnemy import BaseEnemy
from entities.baseGunEnemy import BaseGunEnemy

from shader.shaderProgram import ShaderProgram

from utils.text import Font
from utils.imageLoading import *

from tileStuff.tilemap import TileMap

from classManagers.particleManager import ParticleManager
from classManagers.projectileManager import ProjectileManager
from classManagers.gunCacheManager import GunCache

from weapons.baseGun import BaseGun

from ui.ui import UI

class Game:
  def __init__(self,):
    # because python lacks the const keyword, use all caps to declare constants
    SCREEN_WIDTH = 1000
    SCREEN_HEIGHT = SCREEN_WIDTH // 2
    # the viewport
    self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags=pygame.OPENGL | pygame.DOUBLEBUF)

    # so make a surface (canvas) that is half the size of our viewport. This is a technique to help enlarge the pixel art (and make it stand out)
    self.display = pygame.Surface((SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2),)
    self.clock = pygame.time.Clock()

    self.assets = self.loadAssets()

    self.particleManager = ParticleManager(self,)
    self.projectileManager = ProjectileManager(self)
    self.gunManager = GunCache(self)

    self.shaderProgram = ShaderProgram(self)
    self.font = Font(self,)

    self.tilemap = TileMap(self)

    gun1 = BaseGun(self, self.assets['baseGun'], 10, self.gunManager, self.projectileManager, self.assets['baseProjectile'], 2, 2, True)

    self.player = Player(self, (0, 0), (4, 14), self.assets['baseSprite'], gun1)
    self.scroll = [self.player.pos[0]  - self.display.get_width() // 2, self.player.pos[1]  - self.display.get_height() // 2]


    gun1 = BaseGun(self, self.assets['baseGun'], 30, self.gunManager, self.projectileManager, self.assets['baseProjectile'], 1, 2.5, True)
    self.enemies = [BaseEnemy(self, (0 , 50), (4, 14), self.assets['baseSprite'], 'enemy', True, 4 * self.tilemap.tileSize, 1.5, 180, 30, 5, self.player),]
    self.enemies.append(BaseGunEnemy(self, (0 , 50), (4, 14), self.assets['baseSprite'], 'enemy', True, 4 * self.tilemap.tileSize, 1, 180, 30, 5, self.player, gun1))

    self.ui = UI(self,)

    self.spaceHeld = False

  def reGenerate(self,):
    self.player.pos = [0,0]
    self.tilemap = TileMap(self)

  def loadAssets(self,):
    assets = {
      'baseTile': loadImage('/images/makeshiftSprites/unloaded tile.png'),
      'baseSprite': loadImage('/images/makeshiftSprites/unloaded character.png'),
      'baseGun': loadImage('/images/makeshiftSprites/unloaded gun.png'),
      'baseProjectile': loadImage('/images/makeshiftSprites/blue projectile.png')
    }
    
    return assets

  def renderShadedSprite(self, image, pos, grayscale=False, blur=False, tints=(False, False, False)):
    # get the offset and then render via the shaders
    offsettedPos = (pos[0] - self.scroll[0], pos[1] - self.scroll[1])
    self.shaderProgram.renderIndividualImage(image, offsettedPos, self.display, blur, grayscale, tints)

  def renderNormalSprite(self, image, pos, outlined=False, outlineColor=((255,255,255)), flags=0):
    offsettedPos = (pos[0] - int(self.scroll[0]), pos[1] - int(self.scroll[1]))
    self.display.blit(image, offsettedPos, special_flags=flags)
    if outlined:
      pygame.draw.rect(self.display, outlineColor, pygame.Rect(offsettedPos[0], offsettedPos[1], image.get_width(), image.get_height()), 1)

  def fblits(self, render, flags=0):
    self.display.fblits(render, flags)

  def quitGame(self,):
    pygame.quit()
    sys.exit()

  def run(self,):
    fps = 60
    pygame.mouse.set_visible(False)
    while True:
      self.clock.tick(fps)
      pygame.display.set_caption(str(self.clock.get_fps()))

      self.update()
      self.render()

      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          self.quitGame()
        if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_ESCAPE:
            self.quitGame()

          if event.key == pygame.K_r:
            self.reGenerate()

          if event.key == pygame.K_w:
            self.player.addKeyPressed('w')
          if event.key == pygame.K_s:
            self.player.addKeyPressed('s')
          if event.key == pygame.K_d:
            self.player.addKeyPressed('d')
          if event.key == pygame.K_a:
            self.player.addKeyPressed('a')

          if event.key == pygame.K_UP:
            self.player.addKeyPressed('up')
          if event.key == pygame.K_DOWN:
            self.player.addKeyPressed('down')
          if event.key == pygame.K_RIGHT:
            self.player.addKeyPressed('right')
          if event.key == pygame.K_LEFT:
            self.player.addKeyPressed('left')

          if event.key == pygame.K_SPACE:
            self.spaceHeld = True

        if event.type == pygame.KEYUP:
          if event.key == pygame.K_w :
            self.player.releaseKey('w')
          if event.key == pygame.K_s:
            self.player.releaseKey('s')

          if event.key == pygame.K_d:
            self.player.releaseKey('d')
          if event.key == pygame.K_a:
            self.player.releaseKey('a')

          if event.key == pygame.K_UP:
            self.player.releaseKey('up')
          if event.key == pygame.K_DOWN:
            self.player.releaseKey('down')

          if event.key == pygame.K_RIGHT:
            self.player.releaseKey('right')
          if event.key == pygame.K_LEFT:
            self.player.releaseKey('left')

          if event.key == pygame.K_SPACE:
            self.spaceHeld = False

        if event.type == pygame.MOUSEBUTTONDOWN: 
          if event.button == 1:
            self.player.shooting = True

        if event.type == pygame.MOUSEBUTTONUP:
          if event.button == 1:
            self.player.shooting = False
          
      if self.spaceHeld:
        for i in range(10):
          if random.random() < 0.75:
            c = random.randint(0, 5)
            cs = ((25, 25, 60), (25, 60, 25), (60, 25, 25), (50, 5, 5), (10, 10, 100,), (25, 25, 25))
            self.particleManager.addGlowingParticle(randomAngle(), self.player.pos, random.random() * 4, True, (255, 255, 255), random.random() * 10, random.random() < 0.25, 0, cs[c])
          # else:
            # self.particleManager.addParticle(randomAngle(), self.player.pos, random.random() * 4, True, (255, 255, 255), random.random() * 10, random.random() < 0.8, 0)

  def update(self,):
    # moves the scroll in the direction of the player, smoothing out the closer it gets
    self.scroll[0] += (self.player.pos[0]  - self.display.get_width() // 2 - self.scroll[0]) / 15
    self.scroll[1] += (self.player.pos[1]  - self.display.get_height() // 2 - self.scroll[1]) / 15
    self.player.update(self.tilemap, self.ui.crosshair.getGameCoord(), not pygame.key.get_pressed()[pygame.K_LSHIFT])
    for enemy in self.enemies.copy():
      if enemy.update(self.tilemap, self.particleManager):
        self.enemies.remove(enemy)

  def render(self,):
    self.display.fill((10, 10, 10))
    renderScroll = (int(self.scroll[0]), int(self.scroll[1]))
    self.tilemap.render(self.display, renderScroll)
    # because of how these managers work, handling updates and renders in 1 step is better. Its O(n^2) -> O(n)
    # This ^ will occur a lot, mostly across stuff like enemies where doing(for x in list: ... ) is required
    self.particleManager.update(self.tilemap, renderScroll, self.display)
    self.projectileManager.update(self.tilemap, self.enemies, self.player)
    self.ui.update(renderScroll)

    for enemy in self.enemies:
      if enemy.pos[0] >= renderScroll[0] and enemy.pos[0] <= renderScroll[0] + self.display.get_width() and enemy.pos[1] >= renderScroll[1] and enemy.pos[1] <= renderScroll[1] + self.display.get_height():
        enemy.render()
    self.player.render()
    self.font.render(f'fps: {str(int(self.clock.get_fps()))}  Particles: {str(len(self.particleManager.particles))}  Projectiles: {str(len(self.projectileManager.enemyDamagingProjectiles) + len(self.projectileManager.playerDamagingProjectiles))}', (self.scroll[0], self.scroll[1]))
    self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))
    self.shaderProgram.renderScreen(self.screen, False, False, tints=(False, False, False))

    pygame.display.flip()

pygame.init()
Game().run()

