We want to express $\cos x - \sin x \equiv R \cos(x + \alpha)$:

$$R \cos(x + \alpha) = R\cos x \cos \alpha - R\sin x \sin \alpha$$

Equate the coefficients of $\cos x$ and $\sin x$:

$$R \cos \alpha = 1, \quad R \sin \alpha = 1$$

1. **Find $R$**:

$$R^2 = (R\cos\alpha)^2 + (R\sin\alpha)^2 = 1^2 + 1^2 = 2 \implies R = \sqrt{2}$$

2. **Find $\alpha$**:

$$\tan \alpha = \frac{R\sin\alpha}{R\cos\alpha} = \frac{1}{1} = 1 \implies \alpha = \frac{\pi}{4}$$

So:

$$\cos x - \sin x = \sqrt{2} \cos\left(x + \frac{\pi}{4}\right)$$

Now consider the expression $2 + \cos x - \sin x$:

$$2 + \cos x - \sin x = 2 + \sqrt{2} \cos\left(x + \frac{\pi}{4}\right)$$

Since $-1 \le \cos\left(x + \frac{\pi}{4}\right) \le 1$:

$$\text{Maximum value} = 2 + \sqrt{2}$$

This maximum value occurs when the cosine term is maximum, i.e.:

$$\cos\left(x + \frac{\pi}{4}\right) = 1$$
$$x + \frac{\pi}{4} = 2k\pi \quad \text{for } k \in \mathbb{Z}$$

We want the smallest positive angle $x > 0$:
- If $k = 0$: $x + \frac{\pi}{4} = 0 \implies x = -\frac{\pi}{4}$ (not positive)
- If $k = 1$: $x + \frac{\pi}{4} = 2\pi \implies x = 2\pi - \frac{\pi}{4} = \frac{7\pi}{4}$

Therefore, the maximum value is **$2 + \sqrt{2}$** and the smallest positive angle at which it occurs is **$\frac{7\pi}{4}$** radians.