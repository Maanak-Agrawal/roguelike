import pygame

# make a 'Null' item, it literally does nothing (literally.)
class Inventory:
  def __init__(self, game):
    self.game = game
    self.passiveItems = []
    self.activeItem = None # turn into 'Null' item object

  def addItem(self, item, pos=(0, 0)):
    item.inWorld = False
    oldActive = None
    if item.type == 'passive':
      self.addPassive(item)
    elif item.type == 'active':
      oldActive = self.addActive(item)
      if oldActive:
        oldActive.inWorld = True
        oldActive.setPos(pos)

  def addPassive(self, item):
    self.passiveItems.append(item)
  
  def addActive(self, item):
    oldActive = self.activeItem
    self.activeItem = item
    return oldActive

  # Needs to be expanded a lot (only has the overworld ui rn, no pause or anything).
  def render(self, surf):
    # draw the active item bottom right of the screen with a rectangle around it
    if self.activeItem:
      img = self.activeItem.img
      img = pygame.transform.scale(img, (img.get_width() * 2, img.get_height() * 2))
      SURF_DIMEN = (surf.get_width(), surf.get_height())
      IMG_DIMEN = (img.get_width(), img.get_height())
      MARGIN = 150

      pos = (SURF_DIMEN[0] - IMG_DIMEN[0] - SURF_DIMEN[0] / MARGIN, SURF_DIMEN[1] - IMG_DIMEN[1] - SURF_DIMEN[1] / MARGIN)
      self.game.renderRect((255, 255, 255, 55), pygame.Rect(pos[0] - 1, pos[1] - 1, IMG_DIMEN[0] + 2, IMG_DIMEN[1] + 2), 0, True)
      self.game.renderNormal(img, pos, ui=True)

