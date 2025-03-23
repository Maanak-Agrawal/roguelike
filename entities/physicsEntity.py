from funcs import *
import math


# WILL SLIGHTLY CHANGE ONCE WE HAVE ANIMATIONS IN (subclasses will not see any changes (assuming animations are always supplied here))

class PhysicsEntity():
  def __init__(self, game, pos, size, sprite, entityType):
    self.game = game
    self.pos = list(pos)
    self.size = size
    # this will probably be gone once animations are in
    self.sprite = sprite
    self.type = entityType
    self.flip = False
    # this acts as acceleration, not actual velocity
    self.velocity = [0,0]
    # we will add animation and action stuff (to handle animation) here later

    # this maybe useful for subclasses (when handling ai and not humans)
    self.collisions = {'left': False, 'right': False, 'top': False, 'bottom': False}

  # used in collisions (gets a pygame Rect)
  def getRect(self,):
    return pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])

  # moves and handles collisions  
  def update(self, tilemap, movement=(0,0), collision=True,):
    # reset collisions (for accuracy)
    self.collisions = {'left': False, 'right': False, 'top': False, 'bottom': False}

    # this will combine velocity (actually used as acceleration) and the plugged in movement (to get our actual velocity)
    frameMovement = (movement[0] + self.velocity[0] , movement[1] + self.velocity[1])

    # handles movement and collisions in 2 steps to enable wall slide (and other nice things)
    self.pos[0] += frameMovement[0]
    if frameMovement[0] != 0 and collision:
      self.xCollisions(frameMovement, tilemap,)

    self.pos[1] += frameMovement[1]
    if frameMovement[1] != 0 and collision:
      self.yCollisions(frameMovement, tilemap,)

    # used when rendering to make sure that the entity is facing the right way
    self.flip == movement[0] > 0
    # cycle animation here (will code this later)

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
    # applies the flip (in the future we will need to get the image from the animation and then flip)
    img = pygame.transform.flip(self.sprite, self.flip, False)

    # renders using a central render function
    self.game.renderNormalSprite(img, self.pos)