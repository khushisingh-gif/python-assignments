# Assignment 6: Implement NumPy and check dimensions of an array
import numpy as np

a = np.array(42)                                    # 0-D
b = np.array([1, 2, 3])                             # 1-D
c = np.array([[1, 2, 3], [4, 5, 6]])                # 2-D
d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])  # 3-D

for name, arr in [("a", a), ("b", b), ("c", c), ("d", d)]:
    print(f"Array {name}: dimensions = {arr.ndim}, shape = {arr.shape}")
