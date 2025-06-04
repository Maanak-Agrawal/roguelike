import random
import funcs
import math

from entities.damagableEntity import DamagableEntity

class BaseEnemy(DamagableEntity):
  # long parameter list, kinda a pain but its whatever
  def __init__(self, eventHandler, game, pos, size, sprite, entityType, hp, speed, iFrames, collision, detectionRadius, chasingSteps, movementPauseLength, targetEntity):
    super().__init__(eventHandler, game, pos, size, sprite, entityType, hp, speed, iFrames)
    self.detectionRadius = detectionRadius

    # how long the enemy will chase the player for
    self.chasingSteps = chasingSteps
    self.remainingSteps = 0

    self.movementPauseLength = movementPauseLength
    self.movementCD = 0

    self.collision = collision
    
    self.startPos = pos
    self.targetPos = [0, 0]

    self.targetEntity = targetEntity

    # will basically control behavior. patrol is walking around, chasing is moving to targetPos. (easy to add more)
    self.action = 'patrol'

  def copy(self,):
    return BaseEnemy(self.eventHandler, self.game, self.pos, self.size, self.animation.copy(), self.type, self.maxHp, self.baseSpeed, self.iFrames, self.collision, self.detectionRadius, self.chasingSteps, self.movementPauseLength, self.targetEntity)

  def handle(self, event, data):    
    if (super().handle(event, data)):
      return True

  def hasLineOfSight(self, pos, tilemap):
    # this acts as accuracy. The higher it is the more accurate (but will take significantly longer)
    RAYCAST_STEPS = 45
    raycastVelocity = [(pos[0] - self.pos[0]) / RAYCAST_STEPS, (pos[1] - self.pos[1]) / RAYCAST_STEPS]

    pos = [self.pos[0], self.pos[1]]
    goalTile = tilemap.tileAt(pos)

    for i in range(RAYCAST_STEPS):
      pos[0] += raycastVelocity[0]
      pos[1] += raycastVelocity[1]
      loc = (math.floor(pos[0] // tilemap.tileSize), math.floor(pos[1] // tilemap.tileSize))
      if loc in tilemap.tiles:
        # here we have the actual raycasting functionality:
        tile = tilemap.tiles[loc]
        if tile.solid:
          return False # we dont have LOS
        elif tile == goalTile:
          return True # we have LOS
           
    return False # no LOS

  def posInRadius(self, pos):
    return funcs.getDistance(self.pos, pos) <= self.detectionRadius

  def getVelocity(self):
    if self.movementCD == 0 and self.remainingSteps > 0:
      angle = funcs.getAngle(self.pos, self.targetPos)
      vel = [math.cos(angle), math.sin(angle)]
      if vel[0] != 0:
        vel[0] = self.speed * abs(vel[0]) / vel[0]
      if vel[1] != 0:
        vel[1] = self.speed * abs(vel[1]) / vel[1]
      self.remainingSteps -= 1

      if self.remainingSteps == 0:
        self.movementCD = self.movementPauseLength

      return vel

    if self.movementCD > 0:
      self.movementCD -= 1

    return (0, 0)

  def update(self, tilemap, particleManager):
    self.determineAction(tilemap)
    if self.action == 'patrol':
      self.patrol()
    elif self.action == 'aware':
      self.aware()
    elif self.action == 'chase':
      self.chase()

    movement = self.getVelocity()
    super().update(tilemap, movement, True, particleManager)

    if self.wasDamaged():
      for i in range(4):
        c = random.randint(0, 85)
        particleManager.addParticle(funcs.randomAngle(), self.pos, random.random() * 3, False, (c*2, c*2, c*2), max(3, random.random() * 6), False)      
    if self.dead():
      for i in range(12):
        c = random.randint(0, 125)
        particleManager.addParticle(funcs.randomAngle(), self.pos, random.random() * 3, False, (c*2, c/2, c/2), max(3, random.random() * 6), False)
      return True
    
    return False

  def setRemainingSteps(self, steps):
    if self.remainingSteps == 0:
      self.remainingSteps = steps

  def determineAction(self, tilemap):
    if self.remainingSteps <= 0:
      if not self.posInRadius(self.targetEntity.pos):
        self.action = 'patrol'
      else: 
        self.action = 'aware'
        if self.hasLineOfSight(self.targetEntity.pos, tilemap):
          self.action = 'chase'

  def setTargetEntity(self, entity):
    self.targetEntity = entity

  def patrol(self,):
    # patrol around our starting position
    if self.remainingSteps == 0:
      self.targetPos = ((self.startPos[0] + random.randint(-32, 32), self.startPos[1] + random.randint(-32, 32)))
      self.setRemainingSteps(int(funcs.getDistance(self.pos, self.targetPos)) // 2)

  def aware(self,):
    # move around very little
    if self.remainingSteps == 0:
      self.targetPos = ((self.startPos[0] + random.randint(-16, 16), self.startPos[1] + random.randint(-16, 16)))
      self.setRemainingSteps(int(funcs.getDistance(self.pos, self.targetPos)) // 2)

  def chase(self):
    if self.remainingSteps == 0:
      self.targetPos = self.targetEntity.pos
      self.setRemainingSteps(self.chasingSteps)


  def __str__(self,):
    return f'Enemy {self.type}, Size: {self.size} Hp: {self.hp}, Pos: {self.pos}, Collision: {self.collision} DetectionRadius: {self.detectionRadius}, Speed: {self.speed}, ChasingSteps: {self.chasingSteps}, MovementPauseLength: {self.movementPauseLength}, Target: {self.targetEntity}'
