from movementHandlers.angleMovement import AngleMovement
from damage.damageDealer import DamageDealer
from effects.effectDealer import EffectDealer
from misc.element import Element
import funcs 

# triple inheritance :( (not bad actually, element isnt really directly referenced after __init__)
class Projectile(Element, AngleMovement, DamageDealer):
  # make sure to actually pass in the manager and an image.
  def __init__(self, eventHandler, game, angle, pos, speed, collision, power, damageType, manager, image, timer, type, piercing, additionalEffects=[]):
    Element.__init__(self, eventHandler)
    AngleMovement.__init__(self, game, angle, pos, speed, collision)
    DamageDealer.__init__(self, damageType, power)
    self.piercing = piercing
    self.image = image
    self.manager = manager
    self.timer = timer
    self.type = type
    self.additionalEffects = additionalEffects

  def handle(self, event, data):
    if (event == 'hit'):
      self.hit(data['entity'])    
      self.piercing -= 1
    if (event == 'addEffect'):
      self.additionalEffects.append(data['effect'])

  def copy(self,):
    return Projectile(self.eventHandler, self.game, self.angle, self.pos.copy(), self.speed, self.collision, self.damage, self.damageType, self.manager, self.image, self.timer, self.type, self.piercing, self.additionalEffects.copy())

  def getSurf(self):
    return self.manager.getCachedSurface(self.image, funcs.radianToDegree(self.angle))

  # handles hitting an entity
  def hit(self, entity):
    self.eventHandler.dispatch('damage', data={'sender': self, 'reciever': entity, 'damage': self})
    if (len(self.additionalEffects) > 0):
      for event in self.additionalEffects:
        if (isinstance(event, DamageDealer)):
          self.eventHandler.dispatch('damage', data={'sender': self, 'reciever': entity, 'damage': event})
        elif (isinstance(event, EffectDealer)):
          self.eventHandler.dispatch('effect', data={'sender': self, 'reciever': entity, 'effect': event.copy()})

  def entityCol(self, entity):
    eRect = entity.getRect()
    surf = self.getSurf()
    pos = self.getRenderPos()
    return eRect.collidepoint(pos) or eRect.collidepoint((pos[0] + surf.get_width(), pos[1] + surf.get_height()))

  def update(self, tilemap, ):
    self.timer -= 0.1
    if AngleMovement.update(self, tilemap, ) or self.timer <= 0:
      self.eventHandler.dispatch('dead', data={'sender': self, 'reciever':self.manager, 'projectile': self})

  def render(self,):
    surf = self.getSurf()
    self.game.renderNormal(surf, self.pos)