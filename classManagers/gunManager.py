from weapons.newBaseGun import BaseGun

class GunManager:
  def __init__(self, game):
    self.game = game
    self.cachedBaseImages = {}
    # this will lead to a rotated version of base images
    # 1) Base image 2) rotation degrees
    self.cachedRotatedImages = {}

    # will lead to guns (belonging to certain entities, this is here to make updating/rendering guns on screen easier)
    # 1) entity
    self.guns = {}
