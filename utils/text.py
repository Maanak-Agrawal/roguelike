from utils.imageLoading import *
from funcs import clipSurfaceFromSurface


# this class will have be able to draw stuff.
class Font():
  def __init__(self, game) -> None:
    self.game = game
    # this is the space between letters
    self.spacing: int = 1
    # tedious, this is just the same order of letters as the text sheet
    self.characterOrder: list[str] = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', '1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    self.characters: dict[str: pygame.Surface] = self.getCharacters()
    self.spaceLength: int = self.characters['n'].get_width()


  def getCharacters(self,) -> dict[str: pygame.Surface]:
    # we load it as 1 image so we can manually clip each letter and store it easily
    # storing y values is useless because of the nature of letters being wide and not slim
    fontSheet: pygame.Surface = loadImage('/images/text/text.png')
    currentCharacterWidth: int = 0
    # this is used to figure out where we are in the order of characters
    characterIndex: int = 0

    characters: dict[str: pygame.Surface] = {}
    # this is for (i = 0; i < fontSheet.get_width; i++)
    # basically will iterate through all the x positions in the sheet
    for x in range (fontSheet.get_width()):
      color = fontSheet.get_at((x, 0))
      # this is some color in the sheet that seperates colors
      if color[0] == 41 and color[1] == 255 and color[2] == 209:
        character: pygame.Surface = clipSurfaceFromSurface(fontSheet, (x - currentCharacterWidth, 0), (currentCharacterWidth, fontSheet.get_height()))
        # that gets our letter, so now make the letter correspond
        characters[self.characterOrder[characterIndex]] = character
        characterIndex += 1
        currentCharacterWidth = 0
      else:
        # letter is still continuing
        currentCharacterWidth += 1 

    # now we have all of our characters made. so return it
    return characters

  def render(self, text: str, pos: tuple[int, int] | list[int, int],) -> None:
    additionalOffset: list[int, int] = [0, 0]

    for character in text:
      if character == ' ':
        # add the space width
        additionalOffset[0] += self.spaceLength + self.spacing
      if character in self.characters:
        textImage: pygame.Surface = self.characters[character]
        self.game.renderNormalSprite(textImage, (pos[0] + additionalOffset[0], pos[1] + additionalOffset[1]))
        additionalOffset[0] += textImage.get_width() + self.spacing



