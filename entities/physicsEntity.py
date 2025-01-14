from funcs import *

class PhysicsEntity():
  def __init__(self, game, pos, size, sprite, entityType):
    self.game = game
    self.pos = list(pos)
    self.size = size
    self.sprite = sprite
    self.type = entityType
    self.flip = False
    # this is more so acceleration
    self.velocity = [0,0]
    # we will add animation and action stuff (to handle animation) here later

    self.collisions = {'left': False, 'right': False, 'top': False, 'bottom': False}

  # WILL SLIGHTLY CHANGE ONCE WE HAVE ANIMATIONS IN
  # used in collisions
  def getRect(self,):
    return pygame.Rect(self.pos[0], self.pos[1], self.size[0], self.size[1])
  
  def update(self, tilemap, movement=(0,0), collision=True, offset=(0,0), surf=None):
    self.collisions = {'left': False, 'right': False, 'top': False, 'bottom': False}

    # this will combine velocity and the plugged in movement
    frameMovement = (movement[0] + self.velocity[0] , movement[1] + self.velocity[1])
    self.pos[0] += frameMovement[0]
    if frameMovement[0] != 0 and collision:
      self.xCollisions(frameMovement, tilemap, offset, surf)

    self.pos[1] += frameMovement[1]
    if frameMovement[1] != 0 and collision:
      self.yCollisions(frameMovement, tilemap, offset, surf)

    self.flip == movement[0] > 0
    # cycle animation here (will code this later)

    # decrament the velocity
    if self.velocity[0] != 0:
      self.velocity[0] = max(0, abs(self.velocity[0]) - 1) * (self.velocity[0] / self.velocity[0])
    if self.velocity[1] != 0:
      self.velocity[1] = max(0, abs(self.velocity[1]) - 1) * (self.velocity[1] / self.velocity[1])

  def xCollisions(self, frameMovement, tilemap, offset, surf):
    entityRect = self.getRect()
    for tile in tilemap.physicsTilesAround(self.pos, offset, surf):
      tileRect = tile.getRect(tilemap.tileSize)
      if entityRect.colliderect(tileRect):
        if frameMovement[0] < 0:
          self.collisions['left'] = True
          entityRect.left = tileRect.right
          break
        elif frameMovement[0] > 0:
          self.collisions['right'] = True
          entityRect.right = tileRect.left
          break        
    self.pos[0] = entityRect.x

  def yCollisions(self, frameMovement, tilemap, offset, surf):
    entityRect = self.getRect()
    for tile in tilemap.physicsTilesAround(self.pos, offset, surf):
      tileRect = tile.getRect(tilemap.tileSize)
      if entityRect.colliderect(tileRect):
        if frameMovement[1] < 0:
          self.collisions['top'] = True
          entityRect.top = tileRect.bottom
          break
        elif frameMovement[1] > 0:
          self.collisions['bottom'] = True
          entityRect.bottom = tileRect.top
          break

    self.pos[1] = entityRect.y

  def render(self,):
    img = pygame.transform.flip(self.sprite, self.flip, False)
    self.game.renderNormalSprite(img, self.pos)