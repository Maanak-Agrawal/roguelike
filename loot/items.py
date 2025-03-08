from funcs import *

class Item:
  def __init__(self, rarity, name, description):
    self.name = name
    self.rarity = rarity
    self.description = description

  def pickup(self, inventory):
    inventory.addItem(self)

# effect based things. These can be applied to pretty much anything (we just send them a target and they apply it over time), not used yet. Hoping to make loot soon (maybe next commit!)
class ElementalEffect(Item): 
  def __init__(self, rarity, name, description, effect):
    super().__init__(rarity, name, description)
    self.effect = effect # effect will some elemental effect. This is kinda like a wrapper (just so we can use the same functions for items.)

  def copy(self,):
    return ElementalEffect(self.rarity, self.name, self.description, self.effect)

  def update(self,):
    self.effect.update()

  def addTarget(self, target):
    self.effect.addTarget(target)

class Effect():
  def __init__(self, dur):
    self.dur = dur
    self.targets = {}

  def copy(self,):
    return Effect(self.dur)

  def apply(self, target):
    pass

  def update(self):
    for target in self.targets.copy():
      if self.targets[target]:
        self.apply(target)
        self.targets[target] -= 1
        if target.hp <= 0:
          self.targets.pop(target)
      else:
        self.targets.pop(target)

  def addTarget(self, target):
    self.targets[target] = self.dur

class FireEffect(Effect):
  def __init__(self, dur, damage):
    super().__init__(dur)
    self.damage = damage

  def copy(self,):
    return FireEffect(self.dur, self.damage)

  def apply(self, target):
    target.hp -= self.damage

class PoisonEffect(Effect):
  def __init__(self, dur, damage, slow):
    super().__init__(dur)
    self.damage = damage # this is percentage based. So 0.15 will remove 15% of the targets current health every frame
    self.slow = slow

  def copy(self,):
    return PoisonEffect(self.dur, self.damage, self.slow)

  def apply(self, target):
    # decreases health based on a percentage of their remaining health.
    target.hp -= math.ceil(target.hp * self.damage)
    # speed
    if (self.targets[target] == self.dur):
      target.speed -= (target.speed * self.slow)
    elif (self.targets[target] == 1):
      target.speed += (target.speed * self.slow)