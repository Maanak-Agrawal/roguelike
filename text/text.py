import random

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
