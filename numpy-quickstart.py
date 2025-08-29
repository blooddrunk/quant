from math import pi
import numpy as np

a = np.ones(3, dtype=np.int32)
b = np.linspace(0, pi, 3)
print(a)
print(b)
print(b.dtype.name)
c = a + b
print(c)
print(c.dtype.name)
d = np.exp(c * 1j)
print(d)
print(d.dtype.name)
