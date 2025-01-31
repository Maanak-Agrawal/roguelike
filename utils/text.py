from utils.imageLoading import *
from funcs import clipSurfaceFromSurface


# this class will have be able to draw stuff.
class Font():
  def __init__(self, game):
    self.game = game
    # this is the space between letters
    self.spacing = 2
    # tedious, this is just the same order of letters as the text (sprite) sheet
    self.characterOrder = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    # this will actually load all the images
    self.characters = self.getCharacters()
    # spaces will be equal to the width of 'a'
    self.spaceLength = self.characters['a'].get_width()


  def getCharacters(self,):
    # we load it as 1 image so we can manually clip each letter and store it easily
    fontSheet = loadImage('/images/text/text.png')

    currentCharacterWidth = 0
    # this is used to figure out where we are in the order of characters
    characterIndex = 0
    characters = {}
    # tracking y values is useless (due to the nature of characters shape)
    for x in range (fontSheet.get_width()):
      color = fontSheet.get_at((x, 0))
      # this is some color in the sheet that seperates different characters, if that is the color then we are done with the letter
      if color[0] == 41 and color[1] == 255 and color[2] == 209:
        # this gets our letter
        character = clipSurfaceFromSurface(fontSheet, (x - currentCharacterWidth, 0), (currentCharacterWidth, fontSheet.get_height()))
        # add it into the dictionary and then reset/incrament different things
        characters[self.characterOrder[characterIndex]] = character
        characterIndex += 1
        currentCharacterWidth = 0
      else:
        # letter is still continuing
        currentCharacterWidth += 1 

    # now we have all of our characters made. so return it
    return characters

  # this will render text at a position. 
  # further expand the class to store text and render all text on screen, along with deleting text off screen
  def render(self, text, pos):
    offset = [0, 0]
    # go through each character in the text
    for character in text:
      # space
      if character == ' ':
        # add the space width
        offset[0] += self.spaceLength + self.spacing
      if character in self.characters:
        # gets the image and renders the letter
        textImage = self.characters[character]
        self.game.renderNormalSprite(textImage, (pos[0] + offset[0], pos[1] + offset[1]))
        offset[0] += textImage.get_width() + self.spacing



