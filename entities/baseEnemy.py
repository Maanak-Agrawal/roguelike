import pygame
from funcs import *

from entities.physicsEntity import PhysicsEntity

class BaseEnemy(PhysicsEntity):
  # long parameter list, kinda a pain but its whatever
  def __init__(self, game, pos, size, sprite, entityType, collision, detectionRadius, speed, chasingSteps, movementPauseLength, health):
    super().__init__(game, pos, size, sprite, entityType)

    self.detectionRadius = detectionRadius
    self.speed = speed

    self.health = health

    # how long the enemy will chase the player for
    self.chasingSteps = chasingSteps
    self.remainingSteps = 0

    self.movementPauseLength = movementPauseLength
    self.movementCD = 0

    self.collision = collision
    
    self.startPos = pos
    self.targetPos = None

    # will basically control behavior. patrol is walking around, chasing is moving to targetPos. (easy to add more)
    self.action = 'patrol'

  def hasLineOfSight(self, pos, tilemap):
    # this acts as accuracy. The higher it is the more accurate (but will take significantly longer)
    RAYCAST_STEPS = 300
    raycastVelocity = [(pos[0] - self.pos[0]) / RAYCAST_STEPS, (pos[1] - self.pos[1]) / RAYCAST_STEPS]

    pos = [self.pos[0], self.pos[1]]
    playerTile = tilemap.tileAt(pos)

    for i in range(RAYCAST_STEPS):
      pos[0] += raycastVelocity[0]
      pos[1] += raycastVelocity[1]
      loc = (math.floor(pos[0] / tilemap.tileSize), math.floor(pos[1] / tilemap.tileSize))
      if loc in tilemap.tiles:
        # here we have the actual raycasting functionality:
        tile = tilemap.tiles[loc]
        if tile.solid:
          return False # we have LOS
        elif tile == playerTile:
          return True # we dont have LOS
           
    return False # no LOS

  def playerInRadius(self, playerPos):
    return getDistance(self.pos, playerPos) <= self.detectionRadius

  def getVelocity(self):
    if self.movementCD == 0 and self.remainingSteps > 0:
      angle = getAngle(self.pos, self.targetPos)
      vel = (math.cos(angle), math.sin(angle))

      vel = (
        math.copysign(max(1, abs(vel[0])), vel[0]),
        math.copysign(max(1, abs(vel[1])), vel[1]),
      )

      self.remainingSteps -= 1

      if self.remainingSteps == 0:
        self.movementCD = self.movementPauseLength

      return vel

    self.movementCD = max(0, self.movementCD - 1)

    return (0, 0)

  def update(self, tilemap, player, projectiles):
    self.determineAction(player, tilemap)
    if self.action == 'patrol':
      self.patrol()
    elif self.action == 'aware':
      self.aware()
    elif self.action == 'chase':
      self.chase(player)

    movement = self.getVelocity()
    # we have all of our enemy based movement, now we need some stuff for our gun based movement
    # we can aim straight forwards (when patrol), in the players direction (when aware) and directly at the player (when chase)
    

    self.checkProjectileDamage(projectiles)
    super().update(tilemap, movement, self.collisions)

  def render(self,):
    # self.gun.render()
    img = pygame.transform.flip(self.sprite, self.flip, False)
    self.game.renderShadedSprite(img, self.pos)

  def checkProjectileDamage(self, projectiles):
    collidingProjectiles = []

    enemyRect = self.getRect()
    for projectile in projectiles:
      if enemyRect.collidepoint(projectile.getRenderPos()):
      # stores all the projectiles that actually collide with the enemy (so we can tell the projectileManager to remove them later)
        collidingProjectiles.append(projectile)
        self.health -= projectile.power
        if self.health <= 0:
          print('enemy dead ' + str(self.health))
    
  def setRemainingSteps(self, steps):
    if self.remainingSteps == 0:
      self.remainingSteps = steps

  def determineAction(self, player, tilemap):
    if not self.playerInRadius(player.pos):
      self.action = 'patrol'
    else: 
      self.action = 'aware'
      if self.hasLineOfSight(player.pos, tilemap):
        self.action = 'chase'

  def patrol(self,):
    # patrol around our starting position
    if self.remainingSteps == 0:
      self.targetPos = ((self.startPos[0] + random.randint(-32, 32), self.startPos[1] + random.randint(-32, 32)))
      self.setRemainingSteps(int(getDistance(self.pos, self.targetPos)) // 2)

  def aware(self,):
    # move around very little
    if self.remainingSteps == 0:
      self.targetPos = ((self.pos[0] + random.randint(-16, 16), self.pos[1] + random.randint(-8, 8)))
      self.setRemainingSteps(int(getDistance(self.pos, self.targetPos)) // 2)

  def chase(self, player):
    self.targetPos = player.pos
    self.setRemainingSteps(self.chasingSteps)

