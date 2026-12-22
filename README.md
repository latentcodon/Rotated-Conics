# Rotated conics

How can I find the asymptotes of a tilted hyperbola without rotating the axes?

![Two branches of the conic, its center and both asymptotes](figure.svg)

Open `index.html` and drag the slider from 1 to −8. The two branches approach a pair of intersecting lines. The button labeled **Show asymptotes** jumps directly to that value.

## Translation and factorization

Start with

$$x^2/4+xy-(y-4)^2=k.$$

The center is $(-4,2)$. Translating by $X=x+4$ and $Y=y-2$ gives

$$X^2/2-(Y-X/2)^2=k+8.$$

For $k=1$ the right side is 9. At $k=-8$ it vanishes, so the equation factors into two lines through the center.

$$y-2=\frac{1\pm\sqrt{2}}{2}(x+4).$$

The browser draws the two branches parametrically. At the degenerate value it draws the two exact lines.

## Reproduce the checks

Run `python3 verify.py`. It checks the translated identity at 1,681 points, verifies the two slopes and tests both branches for all 90 nondegenerate slider positions. The script uses the Python standard library.
