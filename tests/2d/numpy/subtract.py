from ulab import numpy as np

a = np.array([-32768, -1, 0, 1, 32767], dtype=np.int16)
b = np.array([0.5, 0.5, 0.5, 0.5, 0.5], dtype=np.float)

print(a - b)
print(a - 0.5)
print(b - a)
