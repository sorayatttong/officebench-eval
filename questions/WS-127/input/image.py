# -*- coding: utf-8 -*-
"""图像处理：pillow"""
from PIL import Image

im = Image.new("RGB", (100, 100), color="red")
im.save("red.png")
print("pillow image saved")