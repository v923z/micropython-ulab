try:
    from ulab import numpy as np
except:
    import numpy as np

# Operations on views that leave out columns, rows or both: at the end of each row the data
# pointer has to step back to the beginning of the row, and on to the next one. For a dense
# array the next row begins where the row ends, for such a view it doesn't.

a = np.array(range(20), dtype=np.float).reshape((4, 5))
b = np.array(range(20), dtype=np.uint8).reshape((4, 5))

left, right = a[:-1, 1:], a[:-1, :-1]

print(left + right)
print(left - right)
print(left * right)
print(left * 2.0)
print(2.0 * left)
print(left / (right + 1.0))
print(left ** 2)
print(left == right + 1.0)
print(left != right)
print(left < a[1:, :-1])
print(left >= a[1:, :-1])

# every second column, every second row, and both
print(a[:, ::2] + a[:, ::2])
print(a[::2, :] + a[::2, :])
print(a[::2, ::2] * a[1::2, ::2])
print(a[::-1, ::-1][:, 1:] - a[:, 1:])

# integers
print(b[:, 1:] + b[:, :-1])
print(b[1:, 1:] * b[:-1, :-1])
print(b[:, 1:] == b[:, :-1] + 1)

# a view on one side, a dense array or a row on the other
print(left + np.ones((3, 4)))
print(np.ones((3, 4)) + left)
print(left + np.array([10.0, 20.0, 30.0, 40.0]))

# in place
c = np.zeros((3, 4))
c += left
c -= right
print(c)
c = np.array(range(20), dtype=np.float).reshape((4, 5))
c[:-1, 1:] *= a[:-1, :-1]
print(c)

# functions of a view
print(np.sqrt((a * a)[:-1, 1:]))
print(np.floor(a[1:, ::2] / 2.0))
