# this wont really have much code, just a bunch of thinking and then some mock-up code


damageThinking = '''
MAIN COMPONENTS ---------------------------------
1) Max hp
2) cur hp
3) damage to apply
4) Feedback
  a) e.g. particles or shader

There are a few clever ways we can handle this
The best way is just making a small class that handles all of this


ISSUES -----------------------------------
The main issue i keep running into is, how will you
  figure out where danmage is coming from


SOLUTIONS -----------------------------
I can easily just have a list with a bunch of numbers
  (numbers is just damage)
  But this wont give us the 'source' of the damage.

1) I could give sources a damage a var and call it damageType
  This could be a simple string, 'fire' 'ice' 'poision' etc...

  Then, we could keep the list, but instead of having numbers, i can store damageObjects
  When i say damageObjects, i dont mean a unique class. The source of damage is gonna be a class (maybe a projectile or effect)
  We can easily access all attributes needed to apply damage this way.

  This would require 1 minor inconvenience - We'd need to make a base class
    The base class would contain a few variables - damage, damageType. 
    The damageType can be a few things - 'piercing', 'blunt', 'fire', 'ice', etc...
    
    To apply damage we will use a function (flexibility we can just make a new class inherit, and then change the function.)
'''

# (read the bottom section of the string for clarity)
class DamageDealer:
  def __init__(self, damage, damageType):
    self.damage = damage
    self.damageType = damageType 
  # damageHandler not used here. But thats fine, subclasses will 1000% need this and havingit here lets us avoid an extra check whereever this is called
  # ^^ basically just says damageDealer isnt used and its fine cause it helps with flexibility and maintaining clean code
  def getDamage(self, damageHandler): 
    return self.damage

# this uses max hp, not current hp.
class PercentageDamageDealer(DamageDealer):
  def __init__(self, damage, damageType):
    super().__init__(damage, damageType)
  
  def getDamage(self, damageHandler):
    return (self.damage * damageHandler.maxHp)

#-----------------------------NOT SURE IF THIS CLASS IS NECESSARY, ITS REALLY ONLY ADDING A LIST, FUNCTION, AND A FOR LOOP------------------------
class DamageHandler:
  def __init__(self, hp, entity):
    self.maxHp = hp
    self.hp = hp
    self.entity = entity # the entity that the object will 'belong' to.

    # what i dont know is how to figure out where damage is recieved from.
    self.damages = []

  def addDamage(self, damageDealer):
    self.damages.append(damageDealer)

  def update(self,):
    # apply all damage and then clear damages
    for damageDealer in self.damages:
      self.hp -= damageDealer.getDamage(self)
      # we can have different effects here (we have access to the damageDealer's damageType)
      '''for example:
      if (damageDealer.damageType == 'fire'):
        particleManager.addProjectile('fire', self.entity.pos)
      
      That would work in theory, but im not sure entity will be stored here, maybe 
      '''
    self.damages.clear()


# what a projectile would look like:
class Projectile(DamageDealer):
  def __init__(self, damage, damageType):
    super().__init__(damage, damageType)


  # pretend like it has all the functionality the current projectile has, only power would move to be part of the damage

# heres an enemy (again, pretend it has all the functionality we need it to have.)
class Enemy():
  def __init__(self, enemyInitAttributes, hp, ):
    self.damageHandler = DamageHandler(hp, self) # this will handle all health related things now (instead of the enemy directly handling it.)


#So we can do the 'damageHandler' approach (pictured before), or we can just throw the functionality into a base class and just call it DamagableEntity:
class DamagableEntity: #(BaseEntity)
  def __init__(self, entityAttributes, hp):
    self.maxHp = hp
    self.hp = hp

    self.damages = []
    
    # super().__init__(entityAttributes)

  def addDamage(self, damageDealer):
    self.damages.append(damageDealer)

  def update(self, entityUpdateParametersHere):
    for damageDealer in self.damages:
      self.hp -= damageDealer.getDamage(self)
      # we can have different (visual) effects here (since we have access to the damageDealer's damageType)
      '''  for example:
      if (damageDealer.damageType == 'fire'):
        particleManager.addProjectile('fire', self.pos)
      '''

    self.damages.clear()

    # super.update(entityUpdateParametersHere)




pros = '''

DamageHandler
1) can be thrown into anything that may need to recieve damage
2) Easy to work with

----------------vs------------------------

DamagableEntity
1) Easy to work with overall.
2) All damagableEntities can just inherit from this and BOOM!
'''

cons = '''

DamageHandler
1) Has an extra step to access damage/health based attributes (because entities forced to have a 'damageHandler' variable and an object)

---------------vs-------------------------

DamagableEntity
1) Nothing really.

'''

'''
DamagableEntity makes more sense.

Things to add:
immunity & resistance/weakness support.
Simple really. Have a map:

Structure:
modifiers = {
  'damageTypeHere': (float here representing modifier)
}

Example:
modifiers = {
  'fire': 0.0, (this is immunity)
  'ice': 2.0, (weakness)
  'poision': 0.5, (weakness)
}

'''