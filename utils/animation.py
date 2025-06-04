import pygame
from funcs import *

class Animation():
  def __init__(self, frames, frameDuration=5, loopAnim=True, paused=False, pauseFrame=0, pauseDuration=5,):
    # quick explanation. frameTimer / frameDuration is the current image we will see.
    self.lastUpdateTime = pygame.time.get_ticks()
    self.frameTimer = 0 # will cycle through the frames Remember: ^^^
    self.frames = frames
    self.frameDuration = frameDuration # how long we want each frame to stay on screen
    self.loop = loopAnim
    
    # will only be used when loop = false
    self.done = False

    # pause specific attributes
    self.paused = paused
    self.pauseFrame = pauseFrame
    self.pauseDuration = pauseDuration
    self.unPauseTimer = 0

  def copy(self,):
    return Animation(self.frames, self.frameDuration, self.loop, self.paused, self.pauseFrame, self.pauseDuration)

  def update(self,):
    if self.paused:
      # check if the pause is done
      if self.unPauseTimer <= 0:
        self.paused = not self.paused
        self.unPauseTimer = self.pauseDuration
      else:
        # decrament
        self.unPauseTimer -= 1
      return # skips the update sequence

    if self.loop:
      # if you need heres this:
      # animationLength = frameDuration * len(self.frames)
      self.frameTimer = (self.frameTimer + 1) % (self.frameDuration * len(self.frames))
    else:
      # if you need heres this:
      # animationLength = frameDuration * len(self.frames)
      # we subtract 1 to account for list indices starting at 0 instead of 1
      self.frameTimer = min(self.frameTimer + 1, self.frameDuration * len(self.frames) - 1)

      if self.frameTimer == self.frameDuration * len(self.frames) - 1:
        # within our updates, we need to check if the animation is done or not.
        self.done = True

  # this is how the animation frame is found
  def img(self,):
    return self.frames[int(self.frameTimer // self.frameDuration)]
 

  def __str__(self,):
    return f'Frames: {self.frames}, FrameDuration: {self.frameDuration}, TotalDuration: {self.frameDuration * len(self.frames)}, Loop: {self.loop}, '

