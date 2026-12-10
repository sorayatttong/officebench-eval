# -*- coding: utf-8 -*-
"""可视化：matplotlib"""
import matplotlib.pyplot as plt

# 简单绘图
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("matplotlib line")
plt.savefig("plot.png")  # 保存图片，避免阻塞
print("matplotlib plot saved")