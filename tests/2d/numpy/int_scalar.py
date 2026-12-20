try:
    from ulab import numpy as np
except ImportError:
    import numpy as np

# a positive int scalar that doesn't fit int16 must not wrap around
a = np.array([-32768, -1, 0, 1, 32767], dtype=np.int16)
print(a / 32768)
print(a + 32768)
print(a > 32768)
print(a < 40000)

b = np.array([-128, -1, 0, 1, 127], dtype=np.int8)
print(b / 32768)
