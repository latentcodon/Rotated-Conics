"""Numerically verify the translated conic, both lines and the slider."""
from math import cosh, isclose, sinh, sqrt


def original(x, y):
    return x*x/4 + x*y - (y - 4)**2


for x in range(-20, 21):
    for y in range(-20, 21):
        X, Y = x + 4, y - 2
        assert original(x, y) == X**2/2 - (Y - X/2)**2 - 8

for sign in (-1, 1):
    slope = (1 + sign*sqrt(2))/2
    for X in range(-24, 25):
        assert isclose(original(X-4, 2 + slope*X), -8, abs_tol=1e-10)
    for step in range(1, 91):
        k = step/10 - 8
        for j in range(-24, 25):
            t = j/12
            X = sign*sqrt(2*(k+8))*cosh(t)
            Y = X/2 + sqrt(k+8)*sinh(t)
            assert isclose(original(X-4, Y+2), k, abs_tol=1e-10)

print("Verified the translation, both asymptotes and 8,820 branch samples.")
