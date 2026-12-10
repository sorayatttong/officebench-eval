# -*- coding: utf-8 -*-
"""数据处理：numpy, pandas"""
import numpy as np
import pandas as pd

# numpy 示例
arr = np.array([1, 2, 3, 4, 5])
print("numpy mean:", np.mean(arr))

# pandas 示例
df = pd.DataFrame({"A": [1, 2, 3], "B": [4, 5, 6]})
print("pandas head:\n", df.head())