# so actually, what you want to do is write the code in the other file, but once ur done come in here
# do this fragmentShader = ''' then paste the code in
fragmentShader = '''
// define version being used
# version 330 core

// uniforms are kinda like paramaters
uniform sampler2D tex;
uniform bool grayscale;
uniform bool blur;
uniform bvec3 tints;
uniform float flashIntensity;

in vec2 uvs;
out vec4 fColor;

// this is all run in parallel on the gpu (time isnt really an issue, just dont write bad code)
vec3 applyGrayscale(vec3 color){
  return vec3((color.r + color.g + color.b) / 3);
}

vec3 flashEffect(vec3 color){
  const vec3 white = vec3(1.0);
  return mix(color, white, flashIntensity);
}

vec3 blurImage(){
  // mess around with the value inside texel size, looks sick
  const float texelSize = 1.0 / (16 * 30);
  const float blurDivisor = 16.0;
  vec3 blurColor = vec3(0.0);

  // basically average the colors of a box of 3x3 pixels around a pixel
  // take 0,0 pixel and then average the colors of pixels 1,0, 1,-1, 1,1 0,-1 0,1 and then 1 below
  blurColor += texture(tex, uvs + vec2(-1, 1) * texelSize).rgb * 1.0;
  blurColor += texture(tex, uvs + vec2(0, 1) * texelSize).rgb * 2.0;
  blurColor += texture(tex, uvs + vec2(1, 1) * texelSize).rgb * 1.0;
  blurColor += texture(tex, uvs + vec2(-1, 0) * texelSize).rgb * 2.0;
  blurColor += texture(tex, uvs + vec2(0, 0) * texelSize).rgb * 4.0;
  blurColor += texture(tex, uvs + vec2(1, 0) * texelSize).rgb * 2.0;
  blurColor += texture(tex, uvs + vec2(1, -1) * texelSize).rgb * 1.0;
  blurColor += texture(tex, uvs + vec2(0, -1) * texelSize).rgb * 2.0;
  blurColor += texture(tex, uvs + vec2(-1, -1) * texelSize).rgb * 1.0;
  return blurColor / blurDivisor;  
}

vec3 tintColor(vec3 color, int channel){
  const int tintIntensity = 10 / 3;
  if (channel == 0){
    color.r *= tintIntensity;
  } 
  else if (channel == 1){
    color.g *= tintIntensity;
  }
  else if (channel == 2){
    color.b *= tintIntensity;
  }
  return color;
}

void main(){
  vec3 color = texture(tex, uvs).rgb;

  if (blur){
    color = blurImage();
  }
  if (grayscale){
    color = applyGrayscale(color);
  }
  if (tints.r){
    color = tintColor(color, 0);
  }
  if (tints.g){
    color = tintColor(color, 1);
  }
  if (tints.b){
    color = tintColor(color, 2);
  }
  color = flashEffect(color);  
  // 1.0 is called the homogenous number
  fColor = vec4(color.rgb, 1.0);
}


'''