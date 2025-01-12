import pygame
import os

# this file contains functions to help load images
# one for loading single images, and another for loading an array of images
# ^ used to load assets and animations.

# dont worry about why its like this, this is just the path to the file. (all that matters is that it leads to our assets)
basePath: str = '/Users/aggar/OneDrive/Desktop/maanak/VS Code folder/Trio roguelike project/assets'

def loadImage(path:str) -> pygame.Surface:
  # convert helps optimize some stuff behind the hud. We wont see it in effect much.
  image = pygame.image.load(basePath + path).convert_alpha()
  # WE CANT HAVE ANY PURE BLACK IN OUR IMAGES. This makes black completely transparent.
  image.set_colorkey((0,0,0))
  return image

def loadImages(path: str,) -> list[pygame.Surface]:
  images = []
  # what this does is go through all the files inside of some folder. 
  for imgName in sorted(os.listdir(basePath + path)):
    # combine the folder name and / and then the name to get the correct path
    images.append(loadImage(path + '/' + imgName))
  return images 
