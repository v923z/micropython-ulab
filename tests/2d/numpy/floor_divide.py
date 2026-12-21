from ulab import numpy as np

dtypes = (np.uint8, np.int8, np.uint16, np.int16)

for dtype1 in dtypes:
    if dtype1 in (np.int8, np.int16):
        x1 = np.array([-100, -7, 7, 100], dtype=dtype1)
    else:
        x1 = np.array([7, 20, 100, 200], dtype=dtype1)
    for dtype2 in dtypes:
        if (dtype1, dtype2) in ((np.int8, np.uint16), (np.uint16, np.int8)):
            # the result is uint16, see the non-negative cases below
            continue
        if dtype2 in (np.int8, np.int16):
            x2 = np.array([2, -3, 7, -100], dtype=dtype2)
        else:
            x2 = np.array([2, 3, 7, 100], dtype=dtype2)
        print(x1 // x2)

print(np.array([7, 20, 100, 127], dtype=np.int8) // np.array([2, 3, 7, 100], dtype=np.uint16))
print(np.array([7, 20, 100, 40000], dtype=np.uint16) // np.array([2, 3, 7, 100], dtype=np.int8))

# values close to the limits of the dtype
print(np.array([-32768, -32767, 32767], dtype=np.int16) // 3)
print(np.array([-32768, -32767, 32767], dtype=np.int16) // -3)
print(np.array([40000, 65535], dtype=np.uint16) // np.array([2, 3], dtype=np.int8))
print(np.array([-32768, -7, 7], dtype=np.int16) // 2.0)

print(np.array([-3, -2, 2], dtype=np.int16) ** 3.0)
