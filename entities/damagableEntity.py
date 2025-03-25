from entities.physicsEntity import PhysicsEntity
import funcs
import random


class DamagableEntity(PhysicsEntity):
  def __init__(self, game, pos, size, sprite, entityType, hp, speed, iFrame):
    super().__init__(game, pos, size, sprite, entityType)

    self.baseSpeed = speed
    self.speed = self.baseSpeed
    self.maxHp = hp
    self.hp = hp
    self.prevHp = hp
    self.damages = [] # will contain DamageDealer objects (or a subclass of DamageDealer)
    self.effects = [] # will contain EffectDealer objects (or a subclass of EffectDealer)

    self.modifiers = {}
    self.iFrames = iFrame
    self.curIFrame = 0

    self.setModifiers()

  # this will A) Fill modifiers. B) Edit it (if needed)
  # this will be modified more as the game develops and more damage types are added.
  def setModifiers(self,):
    self.modifiers['fire'] = 1.0
    self.modifiers['poison'] = 1.0
    self.modifiers['pierce'] = 1.0
    

    self.modifiers['COMMAND'] = 1.0 # this will always be the same. This CAN never change.
 
  def addDamage(self, damageDealer):
    self.damages.append(damageDealer)

  def addEffect(self, effectDealer):
    self.effects.append(effectDealer)

  def wasDamaged(self,):
    return self.hp != self.prevHp

  def dead(self,):
    return self.hp <= 0.0

  def update(self, tilemap, movement=(0, 0), collision=True, particleManager=None):
    self.speed = self.baseSpeed
    self.prevHp = self.hp
    
    for effectDealer in self.effects.copy():
      if effectDealer.update(self.modifiers):
        self.effects.remove(effectDealer)

    if self.type == 'player':
      print(self.curIFrame)
    if self.curIFrame == 0:
      if self.damages:
        self.curIFrame = self.iFrames
        for damageDealer in self.damages:
          damage = damageDealer.getDamage(self,) * self.modifiers[damageDealer.damageType]
          self.hp -= damage
          particleManager.addParticle(funcs.randomAngle(), self.pos.copy(), random.random() * 2.5, False, (0, 125, 125), 6, False, 0)
    else:
      self.curIFrame -= 1
    self.damages.clear()

    return super().update(tilemap, movement, collision)