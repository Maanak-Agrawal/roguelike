import pygame
import moderngl
from array import array

class ShaderProgram():
  def __init__(self, game):
    self.game = game
    self.ctx = moderngl.create_context()
    fragmentShader, vertexShader = self.loadShaders()
    self.program = self.ctx.program(vertex_shader=vertexShader, fragment_shader=fragmentShader)
    self.quadBuffer = self.createQuadBuffer()
    self.renderObject = self.ctx.vertex_array(self.program, [(self.quadBuffer, '2f 2f', 'vert', 'texcoord')])

    self.time = 0.0


    self.availableShaders = {
      'entity': {
        'redTint'
      }
    }

  def loadShaders(self,):
    path = 'c:/Users/aggar/OneDrive/Desktop/maanak/VS Code folder/Trio roguelike project/shader'
    with open(path + '/fragment.glsl', 'r') as file:
      fragment = file.read()
    with open(path + '/vertex.glsl', 'r') as file:
      vertex = file.read()

    return fragment, vertex

  def createQuadBuffer(self,):
    quadBuffer = self.ctx.buffer(data=array('f', [
      # position (x, y), uv coords (x, y)
      # later this is vert, and then texcoord
      -1.0, 1.0, 0.0, 0.0,  # top left
      1.0, 1.0, 1.0, 0.0,   # top right
      -1.0, -1.0, 0.0, 1.0, # bottom left
      1.0, -1.0, 1.0, 1.0,  # bottom right
    ]))

    return quadBuffer
  
  def surfToTexture(self, surf):
    tex = self.ctx.texture(surf.get_size(), 4)
    tex.filter = (moderngl.NEAREST, moderngl.NEAREST)
    tex.swizzle = 'BGRA'
    tex.write(surf.get_view('1'))
    return tex

  # biggest parameter list our whole game will get
  def renderScreen(self, image, grayscale, blur, tints,):
    self.time += 0

    # make the screen the framebuffer
    self.ctx.screen.use()
    tex = self.surfToTexture(image)
    tex.use(0)
    self.program['tex'] = 0
    self.program['grayscale'] = grayscale
    self.program['blur'] = blur
    self.program['tints'] = tints

    # so this is our final surface, so we can actually just render it
    # triangle strip = good because rectangle
    self.renderObject.render(mode=moderngl.TRIANGLE_STRIP)

    # memory handling. game would get incredibly laggy if this isnt here
    tex.release()

  # you only need image (sorry about that, im implementing it in my game as i go)
  def renderIndividualImage(self, image, pos, goalSurface, blurred=False, grayscale=False, tints=(False, False, False), ):
    # take the image, and create a texture of the same size
    texture = self.surfToTexture(image)
    # link a framebuffer to the texture
    framebuffer = self.ctx.framebuffer(color_attachments=[texture])
    # tell moderngl to render onto this framebuffer.
    framebuffer.use()

    # run the shader and stuff
    texture.use(0)
    self.program['tex'] = 0

    # assign other uniforms (next 3 lines maybe different, they may not even exist)
    self.program['grayscale'] = grayscale 
    self.program['blur'] = blurred
    self.program['tints'] = tints
    self.program['flashIntensity'] = self.time % 0.9
    
    # now render the texture onto the framebuffer (created above)
    texture.swizzle = 'RGBA'
    self.renderObject.render(mode=moderngl.TRIANGLE_STRIP)
    
    # now we have the framebuffer with the data for our surface, so read it onto a pygame surface
    surf = pygame.Surface(image.get_size(), pygame.SRCALPHA)
    framebuffer.read_into(surf.get_buffer(), components=4)

    # now the surface has recieved the data. We can release all of the memory allocated, and just use the surface
    texture.release()
    framebuffer.release()

    # FORK POINT HERE
    # if you want the surface (you can do whatever you want with it). Do this:
    # return surf

   # if you want to just draw do this:
    goalSurface.blit(surf, pos)


