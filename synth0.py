from PIL import Image


grey_pic = Image.open("another.png").convert('L')
x, y = grey_pic.size
new_pic = Image.new(mode="RGB", size=(x,y))

# 0-255, divide into 4 colors
pink_max    = 63
yellow_max  = 127
blue_max    = 191
purple_max  = 255

pink_color    = (247,44,168,255)
yellow_color  = (255,205,81,255)
blue_color    = (20,82,210,255)
purple_color  = (63,11,62,255)


for row in range(x):
  for col in range(y):
    scale = grey_pic.getpixel((row, col))

    if scale > blue_max:
      new_pic.putpixel( (row,col), purple_color)

    elif scale > yellow_max:
      new_pic.putpixel( (row,col), blue_color)
    
    elif scale > pink_max:
      new_pic.putpixel( (row,col), yellow_color)

    else:
      new_pic.putpixel( (row,col), pink_color)
    
    
new_pic.save('synth_porsche0.jpg')
