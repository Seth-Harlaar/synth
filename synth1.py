from PIL import Image
from enum import Enum
import math


# class definitions
class Color(Enum):
  pink = 0
  yellow = 1
  blue = 2
  purple = 3



# calculate tint/shade
def shade(hue):
  # for shading
  alpha = 1
  maxes   = [63, 127, 191, 255]
  colors  = [[247,44,168,255], [255,205,81,255], [20,82,210,255], [63,11,62,255]]

  if hue > maxes[Color.blue.value]:
    new_pixel = colors[Color.purple.value]
    hue = hue - maxes[Color.blue.value]
  
  elif hue > maxes[Color.yellow.value]:
    new_pixel = colors[Color.blue.value]
    hue = hue - maxes[Color.yellow.value]
  
  elif hue > maxes[Color.pink.value]:
    new_pixel = colors[Color.yellow.value]
    hue = hue - maxes[Color.pink.value]
  
  else:
    new_pixel = colors[Color.pink.value]

  # to deal with 0
  hue = hue + 1
  # calculate shade amount
  shade_amount = hue/65*alpha

  # print(new_pixel)
  # shade pixel and return it
  for i in range(3):
    new_pixel[i] = math.floor(new_pixel[i]*shade_amount)

  return new_pixel



grey_pic = Image.open("another.png").convert('L')
x, y = grey_pic.size
new_pic = Image.new(mode="RGB", size=(x,y))

light = (237, 242, 244, 255)
medium = (209, 223, 226, 255)
dark = (182, 202, 208, 255)

# 0-255, divide into 4 colors

for row in range(x):
  for col in range(y):
    scale = grey_pic.getpixel((row, col))
    new_pic.putpixel((row,col), tuple(shade(scale)))
    
new_pic.save('synth_porsche1.jpg')









