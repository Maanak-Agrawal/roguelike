from funcs import *
from misc.element import Element

# ` <- speed belongs in this class, just an annoying re-code i dont wanna do
# this has no interaction, but the base classes 1000% do! 
class PhysicsEntity(Element):
  def __init__(self, eventHandler, game, pos, size, animation, entityType):
    super().__init__(eventHandler)
    self.game = game
    self.pos = list(pos)
    self.size = size
    self.type = entityType
    self.flip = False
    # this acts as acceleration, not actual velocity
    self.velocity = [0,0]

    self.animation = animation
    self.anim = 'idle'

    # this maybe useful for subclasses (when handling ai and not humans)
    self.collisions = {'left': False, 'right': False, 'top': False, 'bottom': False}

  # used in collisions (gets a pygame Rect)
  def getRect(self,):
    return pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

  def setAnim(self, anim):
    if self.anim != anim:
      if anim in self.game.assets[self.type]:
        self.anim = anim
        self.animation = self.game.assets[self.type][self.anim].copy()
      else:
        raise AttributeError(f'ENTITY {self.type} HAD NO ANIMATION: {anim}')

  # moves and handles collisions  
  def update(self, tilemap, movement=(0,0), collision=True,):
    self.collisions = {'left': False, 'right': False, 'top': False, 'bottom': False}

    # this will combine velocity (actually used as acceleration) and the plugged in movement (to get our actual velocity)
    frameMovement = (movement[0] + self.velocity[0] , movement[1] + self.velocity[1])

    self.pos[0] += frameMovement[0]
    if (movement[0] != 0):
      self.flip = movement[0] < 0  
    if frameMovement[0] != 0 and collision:
      self.xCollisions(frameMovement, tilemap,)

    self.pos[1] += frameMovement[1]
    if frameMovement[1] != 0 and collision:
      self.yCollisions(frameMovement, tilemap,)

    self.animation.update()

    # decrament the velocity (acceleration)
    if self.velocity[0] != 0:
      self.velocity[0] = max(0, abs(self.velocity[0]) - 1) * (abs(self.velocity[0]) / self.velocity[0])
    if self.velocity[1] != 0:
      self.velocity[1] = max(0, abs(self.velocity[1]) - 1) * (abs(self.velocity[1]) / self.velocity[1])

  # collisions are very simple (just read it)
  def xCollisions(self, frameMovement, tilemap,):
    entityRect = self.getRect()
    collide = False
    # gets tiles that have collisions enabled
    for tile in tilemap.physicsTilesAround(self.pos,):
      tileRect = tile.getRect(tilemap.tileSize)
      # checks for collision
      if entityRect.colliderect(tileRect):
        # moving left so we collided to the right of the tile 
        if frameMovement[0] < 0:
          self.collisions['left'] = True
          entityRect.left = tileRect.right
          collide = True
          break
        # moving right so we collided to the left of the tile
        elif frameMovement[0] > 0:
          self.collisions['right'] = True
          entityRect.right = tileRect.left
          collide = True
          break        
    
    if collide:
      self.pos[0] = entityRect.x

  def yCollisions(self, frameMovement, tilemap, ):
    entityRect = self.getRect()
    collide = False
    # gets tiles with collisions
    for tile in tilemap.physicsTilesAround(self.pos,):
      tileRect = tile.getRect(tilemap.tileSize)
      # checks for collision
      if entityRect.colliderect(tileRect):
        # moving up and collided with the bottom of the tile
        if frameMovement[1] < 0:
          self.collisions['top'] = True
          entityRect.top = tileRect.bottom
          collide = True
          break
        # moving down and collided with the top of the tile
        elif frameMovement[1] > 0:
          self.collisions['bottom'] = True
          entityRect.bottom = tileRect.top
          collide = True
          break
    
    if collide:
      self.pos[1] = entityRect.y

  def render(self,):
    # applies the flip
    img = pygame.transform.flip(self.animation.img(), self.flip, False)
    # renders using a central render function
    self.game.renderNormal(img, self.pos)