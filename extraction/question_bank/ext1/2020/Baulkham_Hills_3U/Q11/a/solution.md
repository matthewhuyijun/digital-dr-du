Let $u = 1+x$. Then $x = u-1$ and $du = dx$.

Substitute these into the integral:

$$\int \frac{x}{\sqrt{1+x}} \, dx = \int \frac{u-1}{\sqrt{u}} \, du$$
$$\quad = \int \left(u^{1/2} - u^{-1/2}\right) \, du$$
$$\quad = \frac{2}{3}u^{3/2} - 2u^{1/2} + C$$
$$\quad = \frac{2}{3}(1+x)^{3/2} - 2(1+x)^{1/2} + C$$

We can factor out $2(1+x)^{1/2}$:

$$\quad = 2\sqrt{1+x} \left[\frac{1}{3}(1+x) - 1\right] + C$$
$$\quad = \frac{2}{3}\sqrt{1+x}(x-2) + C$$

*Note: Simplification is not strictly required in the marking guidelines, but provides the cleanest final mathematical form.*