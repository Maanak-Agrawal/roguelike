# feel free to add anything to this  of functions. I cant think of much else that is useful
import math
import random
import pygame

# returns distance between 2 points
def getDistance(p1, p2)  :
  return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


# returns angle between 2 positions
def getAngle(p1, p2)  :
  # gets the angle in radians (im not too sure how this works myself)
  return math.atan2(p2[1] - p1[1], p2[0] - p1[0])

# this will return a random angle in radians 
def randomAngle():
  angle = random.random() * 2 *  math.pi
  return angle

def reflectedAngle(incomingAngle, normalAngle):
  # reflects the incoming angle across the normal angle
  reflected = incomingAngle - normalAngle
  reflected = (reflected + math.pi) % (2 * math.pi)
  return reflected

def radianToDegree(radian):
  return abs((radian * -180) / math.pi)

def degreeToRadian(angle):
  return (angle / -180) * math.pi

# take out the image from the surface, and give us the image
def clipSurfaceFromSurface(surf, pos, size):
  handleClipSurf = surf.copy()
  # get the rectangle that the size covers
  clipRect = pygame.Rect(pos[0], pos[1], size[0], size[1])
  handleClipSurf.set_clip(clipRect)

  # finally clip a surf and set colorkey
  clippedSurf = surf.subsurface(handleClipSurf.get_clip()).convert()
  clippedSurf.set_colorkey((0, 0, 0))

  return clippedSurf

def rotateImage(image, imagePos, pivotPos, renderSurface, gameScroll, gameSpace=True):
  if not gameSpace:
    pivotPos = list(pivotPos)
    # edit position since we render everything onto a small surface and then blit onto a 2x size surface (this is here for mouse positions mostly)
    pivotPos[0] -= renderSurface.get_width() // 2
    pivotPos[1] -= renderSurface.get_height() // 2
  
  imagePos = (imagePos[0] - gameScroll[0], imagePos[1] - gameScroll[1])

  # get the angle to the position and then rotate and return it
  angle = radianToDegree(getAngle(imagePos, pivotPos))
  finalImage = pygame.transform.rotate(image, angle).convert_alpha()  
  return finalImage




