# same thing as fragment shader

vertexShader = '''
# version 330 core

in vec2 vert;
in vec2 texcoord;
out vec2 uvs;

void main(){
  uvs = texcoord;
  // this has to look like this. It cant be glPosition or glpos or anything else.
  gl_Position = vec4(vert, 0.0, 1.0);
}
'''