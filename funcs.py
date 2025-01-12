# feel free to add anything to this list of functions. I cant think of much else that is useful
import math
import random
import pygame

# returns distance between 2 pointts
def getDistance(p1: tuple[int, int] | list[int, int], p2: tuple[int, int] | list[int, int]) -> float:
  # math.sqrt is square root
  # ** 2 is squared, ** 3 is power of 3, etc.
  return math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2)


# returns angle between 2 points
def getAngle(p1: tuple[int, int] | list[int, int], p2: tuple[int, int] | list[int, int]) -> float:
  # gets the angle in radians (im not too sure how this works myself)
  return math.atan2(p2[1] - p1[1], p2[0] - p1[0])

# this will return a random angle in radians 
def randomAngle() -> float:
  # random.random() is a random float 0.0 - 0.99
  angle: float = random.random() * 2 *  math.pi
  return angle

def reflectedAngle(incomingAngle, normalAngle):
  # Reflects the incoming angle across the normal
  reflected = incomingAngle - normalAngle
  reflected = (reflected + math.pi) % (2 * math.pi)
  return reflected

def radianToDegree(radian):
  return abs((radian * -180) / math.pi)

def degreeToRadian(angle):
  return (angle / -180) * math.pi



# takes a surface (spritesheet), takes a position (topleft of the image we want to clip), size (size of the image)
# take out the image from the surface, and give us the image
# think of it as cutting a picture from a piece of paper using scissors. But still having access to the original paper with the image (along with the image on its own).
def clipSurfaceFromSurface(surf: pygame.Surface, pos: tuple[int, int] | list[int, int], size: tuple[int, int] | list[int, int]) -> pygame.Surface:
  handleClipSurf: pygame.Surface = surf.copy()
  # get the rectangle that the size covers
  clipRect: pygame.Rect = pygame.Rect(pos[0], pos[1], size[0], size[1])
  handleClipSurf.set_clip(clipRect) # applies the clip (Tyler check documentation)
  clippedSurf: pygame.Surface = surf.subsurface(handleClipSurf.get_clip()).convert() # (Tyler check documentation)
  clippedSurf.set_colorkey((0, 0, 0))
  return clippedSurf.copy()
