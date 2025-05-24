import random

'''
intro status - held in bezier curve already - positive speed
outro status - held in bezier curve as well - negative speed
font - used to render the text

pos - used so we know where to actually render the text
text - the text being represented

HOW TO ANIMATE:

(x axis)
get the point on the curve at the current 'f' (percent through the curve)
just add that to our x pos

(y axis)
same thing but add y instead of x

Things to change - add an 'anomation height', this is basically how drastic the animation is.
So if its (1, 1), then the animation will move the text up to 1 pixel away (on both axis)

How do i make the besier reflect this change while reserving the animation itself?
since we have it normalized, we can just un-normalize it when creating it (and specialize each curve to certain positions).
i use 'toScreen' in the bezierCreator's bezCreationMode, i'd assume this can just be changed to work for world space?
just multiply by the animation scale (height/width you want the animation to change)
and then add by the position.


so text - pos, text, font 10000%
renderedLastFrame - needed for determining outro sequences.
So functions;
  update - just animate it if needed, and then push ourselves into render cycle.

'''

class Text:
  def __init__(self, font, pos, text):
    self.pos = list(pos).copy()
    self.text = text
    self.chars = [[char, pos[1]] for char in self.text]
    self.font = font
    self.renderedLastFrame = False

  def getWidth(self,):
    width = 0
    for pair in self.chars:
      width += self.font.spacing
      if (pair[0] == ' '):
        width += self.font.spaceLength
      width += self.font.characters[pair[0]].get_width()
    return width

  def getHeight(self):
    maxHeight = 0
    for pair in self.chars:
      if (pair[0] == ' '):
        continue
      height = self.font.characters[pair[0]].get_height()
      height += pair[1]
      if (height > maxHeight):
        maxHeight = height

    return maxHeight

  def setText(self, text):
    self.text = text
    
    self.chars = [[text[i], self.pos[1]] for i in range(len(text))]
    

  
  def setPos(self, pos):
    if (pos == self.pos):
      return

    self.pos = pos
    for pair in self.chars:
      pair[1] = pos[1]

  def update(self, render):
    
    modInd = random.randint(0, len(self.chars) - 1)
    self.chars[modInd][1] += (random.random() * random.randint(-1, 1)) / 10

    # update + render sequence
    if (render):
      self.font.addText(self)

    self.renderedLastFrame = render
