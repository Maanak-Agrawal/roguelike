# I WANNA MAKE A PHYSICS ENGINE. (maybe even a game, this stuff is so much fun)

import pygame, sys, math, random

class Point:
  def __init__(self, pos, locked=False):
    self.locked = locked
    self.pos = list(pos)
    self.prevPos = list(pos)  # required for Verlet integration (finding acceleration)
    self.acceleration = [0, 0]

  def applyForce(self, force):
    if not self.locked:
      self.acceleration[0] += force[0]
      self.acceleration[1] += force[1]

  def update(self):
    if self.locked:
      return

    temp = self.pos[:] # the [:] is the same as making a copy
    DAMPNING = 0.99
    velocity = [(self.pos[0] - self.prevPos[0]) * DAMPNING, (self.pos[1] - self.prevPos[1]) * DAMPNING]

    self.pos[0] += velocity[0] + self.acceleration[0]
    self.pos[1] += velocity[1] + self.acceleration[1]
    self.prevPos = temp

    # reset acceleration after applying
    self.acceleration = [0, 0]


class Segment:
  def __init__(self, pointA, pointB, color):
    self.points = (pointA, pointB)
    self.length = self.getLength()
    self.color = color

  def getLength(self):
    return dist(self.points[0].pos, self.points[1].pos)

  def render(self, surf):
    pos1 = (int(self.points[0].pos[0]), int(self.points[0].pos[1]))
    pos2 = (int(self.points[1].pos[0]), int(self.points[1].pos[1]))
    pygame.draw.line(surf, self.color, pos1, pos2)

  def constrain(self):
    p1, p2 = self.points
    dx = p2.pos[0] - p1.pos[0]
    dy = p2.pos[1] - p1.pos[1]
    distance = math.hypot(dx, dy) # gets us distance, but also handles a lot of issues under the hood
    difference = self.length - distance
    if difference == 0 or distance == 0:
      return
    percent = difference / distance / 2 # this will split the offsets correctly (so each segment moves), this can be adjusted (the last '2')

    offsetX = dx * percent
    offsetY = dy * percent

    # these signs have to stay like this
    if not p1.locked:
      p1.pos[0] -= offsetX
      p1.pos[1] -= offsetY
    if not p2.locked:
      p2.pos[0] += offsetX
      p2.pos[1] += offsetY


class Rope:
  def __init__(self, segments):
    self.segments = segments
    self.gravity = [0, 10]
    self.wind = [0, 0]

  def update(self, surf, dt):
    # random wind
    self.wind[0] += (random.uniform(-10, 10) - self.wind[0]) / 8
    self.wind[1] += (random.uniform(-5, 5) - self.wind[1]) / 8


    # updates the points to start (so all of them are up to date)
    g = (self.gravity[0] * dt, self.gravity[1] * dt)
    w = (self.wind[0] * dt, self.wind[1] * dt)
    for segment in self.segments:
      for point in segment.points:
        point.applyForce(g)
        point.applyForce(w)
        point.update()

    # apply constraints multiple times for accuracy
    for i in range(15):
      for segment in self.segments:
        segment.constrain()
      for segment in reversed(self.segments):  # Apply in reverse
        segment.constrain()

    # render (after everything has been fixed)
    for segment in self.segments:
      segment.render(surf)


def quitFunc():
  pygame.quit()
  sys.exit()

def dist(p1, p2):
  return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def createRope(width):
  ROPE_LENGTH = width // 4
  NUM_SEGMENTS = 50
  points = []
  segments = []
  x = width / 2
  y = 0

  colorInc = (255 / NUM_SEGMENTS)

  for i in range(NUM_SEGMENTS + 1):
    locked = i == 0 # Lock the first point
    point = Point((x, y), locked)
    points.append(point)

    color = (255 - i * colorInc, 0 + i * colorInc, 0 + i * colorInc)
    segments.append(Segment(points[i - 1], points[i], color))


    y += ROPE_LENGTH // NUM_SEGMENTS

  return Rope(segments)

def getLockedPoints(rope):
  points = []
  for segment in rope.segments:
    for point in segment.points:
      if point.locked:
        points.append(point)
  return points

def main():
  WIDTH = 1500
  HEIGHT = WIDTH // 2
  screen = pygame.display.set_mode((WIDTH, HEIGHT))
  pygame.display.set_caption('Verlet Rope Simulation')

  rope = createRope(WIDTH)
  clock = pygame.time.Clock()
  FPS = 60
  
  lockedPoints = getLockedPoints(rope)

  topPoint = lockedPoints[0]
  # bottomPoint = lockedPoints[1]
  
  topFollowMouse = False
  bottomFollowMouse = False

  while True:
    pygame.display.set_caption('Verlet Rope Simulation ' + str(int(clock.get_fps())))
    dt = clock.tick(FPS) / 1000
    screen.fill((0, 0, 0))
    if topFollowMouse:
      mousePos = pygame.mouse.get_pos()
      topPoint.pos = list(mousePos)
      topPoint.prevPos = list(mousePos)

    # if bottomFollowMouse:
    #   mousePos = pygame.mouse.get_pos()
    #   bottomPoint.pos = list(mousePos)
    #   bottomPoint.prevPos = list(mousePos)

    rope.update(screen, dt)
    pygame.display.update()

    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        quitFunc()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
          quitFunc()
      
      if event.type == pygame.MOUSEBUTTONDOWN:
        if event.button == 1:
          topFollowMouse = True
        if event.button == 3:
          bottomFollowMouse = True

      if event.type == pygame.MOUSEBUTTONUP:
        if event.button == 1:
          topFollowMouse = False
        if event.button == 3:
          bottomFollowMouse = False


main()
