# This is the thing you paste into the terminal if you want to see it


import pygame
import sys
import time

from funcs import *

from entities.physicsEntity import PhysicsEntity
from entities.gunnerEntity import GunnerEntity
from entities.player import Player
from entities.baseEnemy import BaseEnemy


from shader.shaderProgram import ShaderProgram

from utils.text import Font
from utils.imageLoading import *

from tileStuff.tilemap import TileMap

from classManagers.particleManager import ParticleManager
from classManagers.projectileManager import ProjectileManager

class Game:
  def __init__(self,) -> None:
    # because python lacks the const keyword, use all caps to declare constants
    SCREEN_WIDTH: int = 1000
    SCREEN_HEIGHT: int = SCREEN_WIDTH // 2
    # the viewport
    self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags=pygame.OPENGL | pygame.DOUBLEBUF)

    # so make a surface (canvas) that is half the size of our viewport. This is a technique to help enlarge the pixel art (and make it stand out)
    self.display = pygame.Surface((SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))

    self.assets = self.loadAssets()

    self.particleManager = ParticleManager(self,)
    self.projectileManager = ProjectileManager(self)

    self.shaderProgram = ShaderProgram(self)
    self.font = Font(self,)

    self.tilemap = TileMap(self)
    genStart = time.perf_counter()
    timeTaken = time.perf_counter() - genStart
    self.player = Player(self, (0, 0), (4, 14), self.assets['baseSprite'], self.assets['baseGun'], self.projectileManager)
    self.scroll = [self.player.pos[0]  - self.display.get_width() // 2, self.player.pos[1]  - self.display.get_height() // 2]

    self.enemy = BaseEnemy(self, (0, 50), (4, 14), self.assets['baseSprite'], 'enemy', True, self.tilemap.tileSize, 4, 1.25, 180, 30, 5)

    self.spaceHeld = False
    print(f'Generation took {timeTaken} seconds')

  def reGenerate(self,):
    self.player.pos = [0,0]
    genStart = time.perf_counter()
    self.tilemap = TileMap(self)
    timeTaken = time.perf_counter() - genStart

    print(f'Generation took {timeTaken} seconds')

  def loadAssets(self,):
    assets = {
      'baseTile': loadImage('/images/makeshiftSprites/unloaded tile.png'),
      'baseSprite': loadImage('/images/makeshiftSprites/unloaded character.png'),
      'baseGun': loadImage('/images/makeshiftSprites/unloaded gun.png'),
      'baseProjectile': loadImage('/images/makeshiftSprites/blue projectile.png')
    }
    
    return assets

  def renderShadedSprite(self, image, pos, grayscale=False):
    # get the offset and then render via the shaders
    offsettedPos = (pos[0] - self.scroll[0], pos[1] - self.scroll[1])
    self.shaderProgram.renderIndividualImage(image, offsettedPos, self.display, grayscale, False, (False, True, False))

  def renderNormalSprite(self, image, pos, outlined=False, outlineColor=((255,255,255)), flags=0):
    offsettedPos = (pos[0] - int(self.scroll[0]), pos[1] - int(self.scroll[1]))
    self.display.blit(image, offsettedPos, special_flags=flags)
    if outlined:
      pygame.draw.rect(self.display, outlineColor, pygame.Rect(offsettedPos[0], offsettedPos[1], image.get_width(), image.get_height()), 1)

  def quitGame(self,):
    pygame.quit()
    sys.exit()

  def run(self,):
    clock = pygame.time.Clock()
    fps = 60
    while True:
      clock.tick(fps)
      pygame.display.set_caption(str((clock.get_fps())))

      self.update()
      self.render()

      # i removed the states cause it was a a hassle.      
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
            self.particleManager.addGlowingParticle(randomAngle(), self.player.pos, random.random() * 2, True, (255, 255, 255), random.random() * 10, random.random() < 0.25, 0, (25, 25, 60))
          else:
            self.particleManager.addParticle(randomAngle(), self.player.pos, random.random() * 2, True, (255, 255, 255), random.random() * 10, random.random() < 0.8, 0)

  def update(self,):
    # moves the scroll in the direction of the player, smoothing out the closer it gets
    self.scroll[0] += (self.player.pos[0]  - self.display.get_width() // 2 - self.scroll[0]) / 15
    self.scroll[1] += (self.player.pos[1]  - self.display.get_height() // 2 - self.scroll[1]) / 15
    self.player.update(self.tilemap, self.display, True,)
    self.enemy.update(self.tilemap, self.player)

  def render(self,):
    self.display.fill((10, 10, 20))
    renderScroll = (int(self.scroll[0]), int(self.scroll[1]))
    self.tilemap.render(self.display, renderScroll)
    # because of how these managers work, handling updates and renders in 1 step is better. Its O(n^2) -> O(n)\
    # This ^ will occur a lot, mostly across stuff like enemies where doing( for entity in list: ... ) is required
    self.particleManager.update(self.tilemap, )
    self.projectileManager.update(self.tilemap,)
    self.enemy.render()
    self.player.render()
    self.font.render(f'Particles: {str(len(self.particleManager.particles))} Projectiles: {str(len(self.projectileManager.projectiles))}', (self.player.pos[0] - self.display.get_width() / 4, self.player.pos[1] - self.display.get_height() / 4, ))

    self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (0,0))
    self.shaderProgram.renderScreen(self.screen, False, False, tints=(False, False, False))

    pygame.display.flip()

pygame.init()
Game().run()

