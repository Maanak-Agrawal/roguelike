import pygame, sys
from funcs import *

from damage.damageDealer import DamageDealer

from entities.player import Player

from shader.shaderProgram import ShaderProgram
from misc.eventSystem import EventHandler

from text.font import Font

from utils.imageLoading import *
from utils.spritesheetLoader import getAssets

from tileStuff.tilemap import TileMap

from classManagers.particleManager import ParticleManager
from classManagers.projectileManager import ProjectileManager
from classManagers.gunCacheManager import GunCache
from classManagers.enemyManager import EnemyManager
from classManagers.itemManager import ItemManager

from weapons.baseGun import BaseGun

from ui.ui import UI


class Game:
  def __init__(self,):
    SCREEN_WIDTH = 720
    SCREEN_HEIGHT = SCREEN_WIDTH // 2
    # the viewport
    self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), flags=pygame.OPENGL | pygame.DOUBLEBUF)
    self.display = pygame.Surface((SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2),)
    self.uiDisplay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    self.uiDisplay.set_colorkey((0, 0, 0))

    self.clock = pygame.time.Clock()

    self.assets = getAssets(loadImage('/images/spritesheet/dungeonTilesetSpritesheet.png'))

    self.shaderProgram = ShaderProgram(self)
    self.eventHandler = EventHandler(self)
    self.font = Font(self)

    self.itemManager = ItemManager(self.eventHandler, self, self.font)
    self.particleManager = ParticleManager(self,)
    self.projectileManager = ProjectileManager(self.eventHandler, self)
    self.gunManager = GunCache(self)

    self.tilemap = TileMap(self, )
    self.player = Player(self.eventHandler, self, (0, 0), self.assets['player']['idle'].img().get_size(), self.assets['player']['idle'].copy(), BaseGun(self.eventHandler, self, self.assets['gun']['pistol'], 8, self.gunManager, self.projectileManager, 'normal'))

    self.enemyManager = EnemyManager(self.eventHandler, self)
    self.tilemap.finishInit(self.enemyManager)

    self.scroll = [self.player.pos[0]  - self.display.get_width() // 2, self.player.pos[1]  - self.display.get_height() // 2]
    self.screenShake = 0

    self.ui = UI(self,)

    self.spaceHeld = False

    self.debugText = self.font.createText(f'FPS: {self.clock.get_fps()}', self.scroll)
    self.itemManager.placeItem('fireArrow', (0, 0))
    self.itemManager.placeItem('poisonArrow', (100, 0))

  def reGenerate(self,):
    self.player.pos = [0,0]

    self.particleManager.reset()
    self.projectileManager.reset()
    self.enemyManager.reset()
    self.tilemap.reset(self.enemyManager)

  def renderNormal(self, image, pos, outlined=False, outlineColor=((255,255,255)), flags=0, ui=False):
    renderPos = (pos[0] - int(self.scroll[0]), pos[1] - int(self.scroll[1])) if not ui else (pos[0], pos[1])
    if (not ui):
      self.display.blit(image, renderPos, special_flags=flags)
    else:
      self.uiDisplay.blit(image, renderPos, special_flags=flags)

    if outlined:
      self.renderRect(outlineColor, pygame.Rect(renderPos[0], renderPos[1], image.get_width() - 1, image.get_height() - 1), 1, ui, True)
  
  # offset as in 'Has the rect's pos already been offset properly?'
  def renderRect(self, col, rect, width, ui=False, offset=False):    
    if not ui:
      if not offset:
        rect.x -= int(self.scroll[0])
        rect.y -= int(self.scroll[1])

      pygame.draw.rect(self.display, col, rect, width)
    else:
      pygame.draw.rect(self.uiDisplay, col, rect, width)

  def fblits(self, render, flags=0, ui=False):
    if not ui:
      self.display.fblits(render, flags)
    else:
      self.uiDisplay.fblits(render, flags)

  def quitGame(self,):
    pygame.quit()
    sys.exit()

  def run(self,):
    fps = 60
    pygame.mouse.set_visible(False)
    while True:
      self.clock.tick(fps)
      self.update()
      self.render()

      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          self.quitGame()
        if event.type == pygame.KEYDOWN:
          if event.key == pygame.K_ESCAPE:
            self.quitGame()

          if event.key == pygame.K_m:
            self.eventHandler.dispatch('damage', data={'sender': self, 'reciever': self.player, 'damage': DamageDealer('fire', 20)})

          if (event.key == pygame.K_i):
            self.enemyManager.addEnemy('baseEnemy', self.player.pos)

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

          if event.key == pygame.K_0:
            for e in self.enemyManager.enemies:
              print(e)
            print(len(self.enemyManager.enemies))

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
        for i in range(5):
          if random.random() < 0.75:
            cs = ((25, 25, 60), (25, 60, 25), (60, 25, 25), (50, 5, 5), (10, 10, 100,), (25, 25, 25))
            c = random.randint(0, len(cs) - 1)
            self.particleManager.addGlowingParticle(randomAngle(), self.player.pos, random.random() * 4, True, (255, 255, 255), random.random() * 10, random.random() < 0.25, 0, cs[c])
          else:
            self.particleManager.addParticle(randomAngle(), self.player.pos, random.random() * 4, True, (255, 255, 255), random.random() * 10, random.random() < 0.8, 0)

  def update(self,):
    self.screenShake = max(self.screenShake - 1, 0)

    # moves the scroll in the direction of the player, smoothing out the closer it gets
    self.scroll[0] += (self.player.pos[0]  - self.display.get_width() // 2 - self.scroll[0]) / 15
    self.scroll[1] += (self.player.pos[1]  - self.display.get_height() // 2 - self.scroll[1]) / 15

    self.debugText.setPos([int(self.scroll[0]), int(self.scroll[1])])
    self.debugText.setText(f'FPS: {str(int(self.clock.get_fps()))}')
    self.player.update(self.tilemap, self.ui.crosshair.getGameCoord(self.display), not pygame.key.get_pressed()[pygame.K_LSHIFT], self.particleManager)

  def render(self,):
    self.display.fill((20, 20, 20))
    self.uiDisplay.fill((0, 0, 0))
    renderScroll = (int(self.scroll[0]), int(self.scroll[1]))

    self.tilemap.render(self.display, renderScroll)
    # because of how these managers work, handling updates and renders in 1 step is better. Its O(2n) -> O(n)
    # This ^ will occur a lot, mostly across stuff like enemies where doing(for x in list: ... ) is required
    self.itemManager.update(self.player, pygame.key.get_pressed()[pygame.K_RSHIFT])
    self.projectileManager.update(self.tilemap, self.enemyManager.enemies, self.player,)
    self.enemyManager.update(self.tilemap, self.particleManager, renderScroll, self.display.get_width(), self.display.get_height())
    self.player.render()
    self.particleManager.update(self.tilemap, renderScroll)
    # renders and 'upates' text.
    self.debugText.update(pygame.key.get_pressed()[pygame.K_j])
    self.font.render()
    self.ui.update(self.player.inventory, self.uiDisplay, renderScroll)
    self.screen.blit(pygame.transform.scale(self.display, self.screen.get_size()), (self.screenShake * random.random(), self.screenShake * random.random()))
    self.screen.blit(self.uiDisplay, (0, 0))
    self.shaderProgram.renderScreen(self.screen, False, False, tints=(False, False, False))

    pygame.display.flip()

pygame.init()
# make main eventually, import this class, and litterally just do this as main()
Game().run()

