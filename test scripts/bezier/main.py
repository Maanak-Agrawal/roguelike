import pygame
import sys
import math

'''
The goal here is to draw a bezier curve, allow me to tweak the values of the curve to change it, and draw what it looks like.
So i could make a curve,i could see what it looks like. If i like it i can print out the parameters and use it.
'''

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((1000, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24)


# def lerp(a, b, t):
#   return a + (b - a) * t

# # basically just a bunch of linear interpolations (lerp) combined together.
# def bezier_point(start, pull1, pull2, end, x):

#   A = (lerp(start[0], pull1[0], x), lerp(start[1], pull1[1], x))
#   B = (lerp(pull1[0], pull2[0], x), lerp(pull1[1], pull2[1], x))
#   C = (lerp(pull2[0], end[0], x), lerp(pull2[1], end[1], x))
  
#   D = (lerp(A[0], B[0], x), lerp(A[1], B[1], x))
#   E = (lerp(B[0], C[0], x), lerp(B[1], C[1], x))
  
#   # Final point on the curve
#   position = (lerp(D[0], E[0], x), lerp(D[1], E[1], x))
#   return position


# # define starts and ends
# start = (330, 250)
# end = (380, 275)

# # random pulls since they can be changed (and should prob)
# pull1 = (280, 200)
# pull2 = (380, 425)


# # pre-compute this once so we can draw it later, the actual curve is MUCH more precise.
# curve_points = [bezier_point(start, pull1, pull2, end, t / 100) for t in range(101)]

# t = 0
# speed = 1 # negative just makes it go backwards

# ballPoint = [500, 250] # just a visual for the animations! (only the x coord really matters, the 250 is just an arbitrary value)

# # to let the points be grabby grabbed.
# pull1Grab = False
# pull2Grab = False
# # Pygame loop
# while True:
#   for event in pygame.event.get():
#     if event.type == pygame.QUIT:
#       pygame.quit()
#       sys.exit()

#     if (event.type == pygame.KEYDOWN):
#       if event.type == pygame.K_e:
#         pygame.quit()
#         sys.exit()
      
#       if event.type == pygame.K_e:
#         print(pull1, pull2)

#     # checks if the points are being grabbed    
#     if (event.type == pygame.MOUSEBUTTONDOWN):
#       mpos = pygame.mouse.get_pos()
#       if (math.sqrt(((mpos[0] - pull1[0]) ** 2 + (mpos[1] - pull1[1]) ** 2))) <= 3:
#         pull1Grab = True
#       elif ((math.sqrt(((mpos[0] - pull2[0]) ** 2 + (mpos[1] - pull2[1]) ** 2)))) <= 3:
#         pull2Grab = True
#         pull1Grab = False
#       else:
#         pull2Grab = False
#         pull1Grab = False

#     # releases grabbed points
#     if event.type == pygame.MOUSEBUTTONUP:
#       pull2Grab = False
#       pull1Grab = False

#   # Update t for animation
#   t += speed * 0.01
#   if t >= 1:
#     t = 1
#     speed = -1 if (pygame.key.get_pressed()[pygame.K_w]) else 1
#   elif t <= 0:
#     t = 0
#     speed = 1 if (pygame.key.get_pressed()[pygame.K_w]) else -1

#   if (pull1Grab):
#     pull1 = pygame.mouse.get_pos()
#     curve_points = [bezier_point(start, pull1, pull2, end, t / 100) for t in range(101)]
#   elif (pull2Grab):
#     pull2 = pygame.mouse.get_pos()
#     curve_points = [bezier_point(start, pull1, pull2, end, t / 100) for t in range(101)]

#   ballPoint[1] += (bezier_point(start, pull1, pull2, end, t)[1] - ballPoint[1])
#   point_on_curve = bezier_point(start, pull1, pull2, end, t)

#   # Draw
#   screen.fill((30, 30, 30))

  
#   # the 'surface'
#   pygame.draw.line(screen, (0, 0, 0), (0, 250), (1000, 250), 1)

#   # Draw control lines and points
#   pygame.draw.lines(screen, (100, 100, 100), False, [start, pull1, pull2, end], 1)
#   for pt in [start, end]:
#     pygame.draw.circle(screen, (255, 255, 255), (int(pt[0]), int(pt[1])), 3)

#   for pt in [pull1, pull2]: # draw the pull points in more dark
#     pygame.draw.circle(screen, (125, 125, 125), (int(pt[0]), int(pt[1])), 3)

#   # Draw the curve
#   if len(curve_points) >= 2:
#     pygame.draw.lines(screen, (255, 255, 255), False, curve_points, 1)

#   # Draw the moving dot
#   pygame.draw.circle(screen, (255, 50, 50), (int(point_on_curve[0]), int(point_on_curve[1])), 3)

#   pygame.draw.circle(screen, (255, 255, 255), ballPoint, 8)

#   # Show time value
#   text = font.render(f't = {t:.2f}', True, (255, 255, 255))
#   screen.blit(text, (10, 10))

#   pygame.display.flip()
#   clock.tick(60)



'''
ABOVE IS GOOD LOOKING EASY-TO READ CODE WRITTEN BY MYSELF
its not amazing though. It doesnt use normalized coords (0 - 1 ) which is bad, so i had gpt convert it to the following code:
'''
import pygame
import sys
import math

pygame.init()
screen = pygame.display.set_mode((1000, 600))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 24)

def lerp(a, b, t):
    return a + (b - a) * t

def bezier_point(start, pull1, pull2, end, t):
    A = (lerp(start[0], pull1[0], t), lerp(start[1], pull1[1], t))
    B = (lerp(pull1[0], pull2[0], t), lerp(pull1[1], pull2[1], t))
    C = (lerp(pull2[0], end[0], t), lerp(pull2[1], end[1], t))
    D = (lerp(A[0], B[0], t), lerp(A[1], B[1], t))
    E = (lerp(B[0], C[0], t), lerp(B[1], C[1], t))
    return (lerp(D[0], E[0], t), lerp(D[1], E[1], t))

# Viewport settings
viewport_origin = (300, 50)  # offset from top-left of screen
viewport_size = (400, 400)

# Start and end in 0–1 space
start = (0, 0)
end = (1, 1)
pull1 = (1, 0.5)
pull2 = (0, 0.5)

def to_screen(pt):
    x = viewport_origin[0] + pt[0] * viewport_size[0]
    y = viewport_origin[1] + pt[1] * viewport_size[1]
    return (int(x), int(y))

t = 0
speed = 1

pull1Grab = False
pull2Grab = False

moving_dot = (
        list(to_screen((-0.05, 1.05))),
        list(to_screen((-0.5, 0)))
    )

print(to_screen((0, 0))[0])

# end -> offset - (offset - end)
print((300 - to_screen(end)[0]) - 300)
print((300 - to_screen(start)[0]) - 300)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            for i, ctrl in enumerate([pull1, pull2]):
                sx, sy = to_screen(ctrl)
                if (mx - sx)**2 + (my - sy)**2 <= 5**2: # gpt code (horrible)
                    pull1Grab = i == 0
                    pull2Grab = i == 1

        if event.type == pygame.MOUSEBUTTONUP:
            pull1Grab = pull2Grab = False

    # Update t
    keys = pygame.key.get_pressed()
    t += speed * 0.01
    t = max(0, min(1, t))
    if (t >= 1) and keys[pygame.K_w]:
        speed = -1
    elif (t <= 0) and keys[pygame.K_w]:
        speed = 1

    # Update dragged control points
    mx, my = pygame.mouse.get_pos()
    if pull1Grab or pull2Grab:
        x = (mx - viewport_origin[0]) / viewport_size[0]
        y = (my - viewport_origin[1]) / viewport_size[1]
        if pull1Grab:
            pull1 = (x, y)
        else:
            pull2 = (x, y)

    # Draw
    screen.fill((0, 0, 0))

    # Guide lines
    pygame.draw.line(screen, (60, 60, 60), to_screen((0, 0)), to_screen((0, 1.2)), 1)  # left vertical
    pygame.draw.line(screen, (60, 60, 60), to_screen((1, 0)), to_screen((1, 1.2)), 1)  # right vertical
    pygame.draw.line(screen, (60, 60, 60), to_screen((-0.2, 1)), to_screen((1.2, 1)), 1)  # horizontal base

    pygame.draw.line(screen, (155, 155, 155), to_screen(start), to_screen(pull1), 1)
    pygame.draw.line(screen, (155, 155, 155), to_screen(end), to_screen(pull2), 1)

    for pt in [start, pull1, pull2, end]:
        color = (255, 255, 255) if pt in (start, end) else (180, 180, 180)
        pygame.draw.circle(screen, color, to_screen(pt), 4)

    # Curve
    curve = [to_screen(bezier_point(start, pull1, pull2, end, i / 100)) for i in range(101)]
    pygame.draw.lines(screen, (255, 255, 255), False, curve, 3)

    # Moving dot
    pygame.draw.circle(screen, (255, 0, 0), (to_screen(bezier_point(start, pull1, pull2, end, t))), 5)

    moving_dot[0][0] += (to_screen(bezier_point(start, pull1, pull2, end, t))[0] - moving_dot[0][0])
    moving_dot[1][1] += (to_screen(bezier_point(start, pull1, pull2, end, t))[1] - moving_dot[1][1])

    pygame.draw.circle(screen, (255, 255, 255), moving_dot[0], 3)
    pygame.draw.circle(screen, (255, 255, 255), moving_dot[1], 3)



    # Time text
    text = font.render(f't = {t:.2f}', True, (255, 255, 255))
    screen.blit(text, (10, 10))

    pygame.display.flip()
    clock.tick(60)
