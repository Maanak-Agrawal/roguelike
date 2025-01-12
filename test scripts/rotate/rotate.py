import pygame, sys, math

pygame.init()


# returns angle between 2 points
def getAngle(p1: tuple[int, int] | list[int, int], p2: tuple[int, int] | list[int, int]) -> float:
  # gets the angle in radians (im not too sure how this works myself)
  return math.atan2(p2[1] - p1[1], p2[0] - p1[0])

screen = pygame.display.set_mode((400, 400),)

# image = pygame.image.load('/Users/aggar/OneDrive/Desktop/maanak/VS Code folder/Trio roguelike project/assets/images/makeshiftSprites/unloaded character.png').convert()

image = pygame.image.load('/Users/aggar/OneDrive/Desktop/maanak/VS Code folder/Trio roguelike project/test scripts/rotate/blueBullet2.png').convert_alpha()
image.set_colorkey((0,0,0))

angle = 0

while True:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      pygame.quit()
      sys.exit()
    
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_ESCAPE:
        pygame.quit()
        sys.exit()

  mousePos = pygame.mouse.get_pos()  
  # makes it follow the mouse
  angle = (getAngle((200, 200), mousePos) * -180) / math.pi
  
  # will slowly rotate
  # angle += 0.1 % 360

  screen.fill((125,125,125))
  image2 = pygame.transform.scale(image, (25, 25))
  image2 = pygame.transform.rotate(image2, int(angle))

  # uncomment this to make it work properly
  screen.blit(image2, (200 - int(image2.get_width() / 2), int(200 - image2.get_height() / 2)))

  # i suggest moving this up to 200, 100 (the angle will be wrong if u want it to follow the mouse, which is fine)
  # to see the difference ^
  # screen.blit(image2, (200, 200))

  pygame.display.update()

# TLDR - to rotate an image (and not get any distortion) draw at the rotated images center (vs the top left of it)
