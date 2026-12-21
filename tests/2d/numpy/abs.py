from ulab import numpy as np

print(abs(np.array([1, 40000, 3, 50000, 5, 60000, 7, 65535], dtype=np.uint16)))
print(abs(np.array([1, 2, 3, 200, 5, 6, 7, 255], dtype=np.uint8)))
print(abs(np.array([1, 0, 1, 1, 0, 1, 1, 1], dtype=np.bool)))
print(abs(np.array([-128, -1, 0, 127], dtype=np.int8)))
print(abs(np.array([-32768, -1, 0, 32767], dtype=np.int16)))
print(abs(np.array([-1.5, 0.0, 2.5], dtype=np.float)))
