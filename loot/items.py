from funcs import *

class Item:
  def __init__(self, game, rarity, name, description, pos, img, type):
    self.game = game
    self.img = img
    self.name = name
    self.rarity = rarity
    self.description = description

    self.worldPos = pos

    self.inWorld = True

    self.type = type # will be passive/active (idk why i have this)

  def copy(self,):
    return Item(self.game, self.rarity, self.name, self.description, self.worldPos, self.img, self.type)

  def canPickup(self, player):
    return getDistance(player.pos, self.worldPos) <= player.lootDetection

  def update(self, pickup, inventory, player):
    if self.inWorld:
      self.worldUpdate(pickup, inventory, player)
    else:
      self.inventoryUpdate()

  # loot would be this:
  def worldUpdate(self, pickup, inventory, player):
    self.render()
    if pickup and self.canPickup(player):
      inventory.addItem(self, player.pos.copy())
      self.inWorld = False

  # item updates handled here:
  def inventoryUpdate(self,):
    pass

  def render(self,):
    self.game.renderNormalSprite(self.img, self.worldPos,)

class ElementalItem(Item):
  def __init__(self, game, rarity, name, description, pos, img, type, effect):
    super().__init__(game, rarity, name, description, pos, img, type)
    self.effect = effect

  def copy(self,):
    return ElementalItem(self.game, self.rarity, self.name, self.description, self.worldPos, self.img, self.type, self.effect)

  def inventoryUpdate(self):
    self.effect.update()
  
  def apply(self, entity):
    self.effect.addTarget(entity)

class FireShots(ElementalItem):
  def __init__(self, game, rarity, name, description, pos, img, hitsRequired):
    super().__init__(game, rarity, name, description, pos, img, 'passive',FireEffect(15, 1))
    self.hitsRequired = hitsRequired
  
  def apply(self, entity):
    self.hitsRequired -= 1
    if (self.hitsRequired <= 0):
      self.effect.addTarget(entity)

# -----------------------------------EFFECTS--------------------------------------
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
        if target.hp < 0:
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
    target.hp -= self.damage # directly alter entity hp

class PoisonEffect(Effect):
  def __init__(self, dur, damage, slow):
    super().__init__(dur)
    self.damage = damage # this is percentage based. So 0.15 will remove 15% of the targets current health every frame
    self.slow = slow

  def copy(self,):
    return PoisonEffect(self.dur, self.damage, self.slow)

  def apply(self, target):
    # decreases health based on a percentage of their remaining health.
    target.hp -= target.hp * self.damage
    # speed
    if (self.targets[target] == self.dur):
      target.speed -= (target.speed * self.slow)
    elif (self.targets[target] == 1) or target.hp <= 0:
      target.speed += (target.speed * self.slow)



