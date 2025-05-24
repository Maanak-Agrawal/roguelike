import pygame
import sys

def lerp(a, b, t):
  return a + (b - a) * t

def bezierPoint(start, pull1, pull2, end, x):
  A = (lerp(start[0], pull1[0], x), lerp(start[1], pull1[1], x))
  B = (lerp(pull1[0], pull2[0], x), lerp(pull1[1], pull2[1], x))
  C = (lerp(pull2[0], end[0], x), lerp(pull2[1], end[1], x))
  
  D = (lerp(A[0], B[0], x), lerp(A[1], B[1], x))
  E = (lerp(B[0], C[0], x), lerp(B[1], C[1], x))
  
  # Final point on the curve
  position = (lerp(D[0], E[0], x), lerp(D[1], E[1], x))
  return position

class Bessier():
  def __init__(self, points):
    if (len(points) != 4):
      print('INVALID NUMBER OF POINTS CONTAINED WITHIN POINTS!!')
      points[-100000] = "WRONG!"

    self.t = 0
    self.speed = 1.0
    self.points = points

  def update(self,):
    # 'traverse' the curve
    self.t += self.speed * 0.01
    # dont reverse (since this is used for animation, we may not want to immediately reverse.)
    if self.t >= 1:
      self.t = 1
    elif self.t <= 0:
      self.t = 0

  # so python is wierd and this is actually faster (since we have less attribute lookups happening)
  def bezierPoint(self):
    return bezierPoint(self.points[0], self.points[1], self.points[2], self.points[3], self.t)

  def setSpeed(self, newSpeed):
    self.speed = newSpeed

class BessierCreator():
  def __init__(self):
    self.savedBez = {} # will store the base besier with start/ends at (0, 0) and (1, 1)
    self.loadSave()

  def loadSave(self,):
    self.savedBez = {
      'test': Bessier([(0, 0), (1.275, 0.26), (0.9925, 1.355), (1, 1)])
    }

  def bezCreationMode():
    def toScreen(pt):
      x = viewportOrigin[0] + pt[0] * viewportSize[0]
      y = viewportOrigin[1] + pt[1] * viewportSize[1]
      return (int(x), int(y))

    screen = pygame.display.set_mode((1000, 600))
    clock = pygame.time.Clock()
    viewportOrigin = (300, 50)
    viewportSize = (400, 400)

    start = (0, 0)
    end = (1, 1)
    pull1 = (1, 0.5)
    pull2 = (0, 0.5)

    t = 0
    speed = 1

    pull1Grab = False
    pull2Grab = False
    moving_dot = (
      list(toScreen((-0.05, 1.05))),
      list(toScreen((-0.5, 0)))
    )
    while (True):
      for event in pygame.event.get():
        if (event.type == pygame.QUIT):
          pygame.quit()
          sys.exit()

        if (event.type == pygame.KEYDOWN):
          if (event.key == pygame.K_e):
            print(f'Bessier([{start}, {pull1}, {pull2}, {end}])')
        
        if (event.type == pygame.MOUSEBUTTONDOWN):
          mx, my = pygame.mouse.get_pos()
          for i, ctrl in enumerate([pull1, pull2]):
            sx, sy = toScreen(ctrl)
            if (mx - sx) ** 2  + (my - sy) **2 < 5 ** 2:
              pull1Grab = i == 0
              pull2Grab = i == 1
        
        if (event.type == pygame.MOUSEBUTTONUP):
          pull1Grab = False
          pull2Grab = False
        
      t += speed * 0.01
      if (t >= 1):
        speed = -1
      elif (t <= 0):
        speed = 1
      
      mx, my = pygame.mouse.get_pos()
      x = (mx - viewportOrigin[0]) / viewportSize[0]
      y = (my - viewportOrigin[1]) / viewportSize[1]
      if (pull1Grab):
        pull1 = (x, y)
      elif (pull2Grab):
        pull2 = (x, y)

      screen.fill((0, 0, 0))

      # Guide lines
      pygame.draw.line(screen, (60, 60, 60), toScreen((0, 0)), toScreen((0, 1.2)), 1)  # left vertical
      pygame.draw.line(screen, (60, 60, 60), toScreen((1, 0)), toScreen((1, 1.2)), 1)  # right vertical
      pygame.draw.line(screen, (60, 60, 60), toScreen((-0.2, 1)), toScreen((1.2, 1)), 1)  # horizontal base

      pygame.draw.line(screen, (155, 155, 155), toScreen(start), toScreen(pull1), 1)
      pygame.draw.line(screen, (155, 155, 155), toScreen(end), toScreen(pull2), 1)

      for pt in [start, pull1, pull2, end]:
          color = (255, 255, 255) if pt in (start, end) else (180, 180, 180)
          pygame.draw.circle(screen, color, toScreen(pt), 4)

      # Curve
      curve = [toScreen(bezierPoint(start, pull1, pull2, end, i / 100)) for i in range(101)]
      pygame.draw.lines(screen, (255, 255, 255), False, curve, 3)

      # Moving dot
      pygame.draw.circle(screen, (255, 0, 0), (toScreen(bezierPoint(start, pull1, pull2, end, t))), 5)

      moving_dot[0][0] += (toScreen(bezierPoint(start, pull1, pull2, end, t))[0] - moving_dot[0][0])
      moving_dot[1][1] += (toScreen(bezierPoint(start, pull1, pull2, end, t))[1] - moving_dot[1][1])

      pygame.draw.circle(screen, (255, 255, 255), moving_dot[0], 3)
      pygame.draw.circle(screen, (255, 255, 255), moving_dot[1], 3)


      pygame.display.flip()
      clock.tick(60)

  def generateBez(self, pos, bType, animationScale):
    if not (bType in self.savedBez):
      print('WRONG')
      pos[-100] = 'WRONG AGAIN'
    
    # take the besier, unpack its points, and offset them all so that the start and end have the same
    newPoints = self.savedBez[bType].points.copy()
    # offset points:
    for i in range(4):
      p = list(newPoints[i])
      # un-normalize:
      p[0] *= animationScale[0]
      p[1] *= animationScale[1]
      # move it to the position.
      p[0] += pos[0]
      p[1] += pos[1]

      newPoints[i] = p
      


    newBez = Bessier(newPoints)
    return newBez

# BessierCreator.bezCreationMode()