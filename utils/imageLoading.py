import pygame
import os

# this file contains functions to help load images
# one for loading single images, and another for loading an array of images
# ^ used to load assets and animations.

# dont worry about why its like this, this is just the path to the file. (all that matters is that it leads to our assets)
# this will change depending on the users file location. 
basePath = '/Users/aggar/OneDrive/Desktop/maanak/VS Code folder/Trio roguelike project/assets'

def loadImage(path):
  # convert helps optimize some stuff behind the hood. We wont see it in effect much (speeds game up by roughly 20x)
  image = pygame.image.load(basePath + path).convert_alpha()
  # WE CANT HAVE ANY PURE BLACK IN OUR IMAGES. This makes black completely transparent.
  image.set_colorkey((0,0,0))
  return image

# goes through all files in a folder and loads every image (using load image ^^)
def loadImages(path):
  images = []
  # goes through all the files in the folder (sorted is there to support more operating systems) 
  for imgName in sorted(os.listdir(basePath + path)):
    # combine the folder name + / + the name to get the correct path
    images.append(loadImage(path + '/' + imgName))
  return images 
