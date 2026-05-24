Since $\alpha$ and $\beta$ are the roots of $x^2 + mx + n = 0$, we have by Viet's formulas:

$$\alpha + \beta = -m$$
$$\alpha\beta = n$$

Now consider the second quadratic equation $nx^2 - mx + 1 = 0$.
Using the quadratic formula to solve for $x$:

$$x = \frac{-(-m) \pm \sqrt{(-m)^2 - 4n(1)}}{2n} = \frac{m \pm \sqrt{m^2 - 4n}}{2n}$$

Substitute $m = -(\alpha + \beta)$ and $n = \alpha\beta$:

$$x = \frac{-(\alpha + \beta) \pm \sqrt{[-(\alpha + \beta)]^2 - 4\alpha\beta}}{2\alpha\beta}$$
$$\quad = \frac{-(\alpha + \beta) \pm \sqrt{(\alpha + \beta)^2 - 4\alpha\beta}}{2\alpha\beta}$$

Simplify the term inside the square root:

$$(\alpha + \beta)^2 - 4\alpha\beta = \alpha^2 + 2\alpha\beta + \beta^2 - 4\alpha\beta = \alpha^2 - 2\alpha\beta + \beta^2 = (\alpha - \beta)^2$$

So:

$$x = \frac{-(\alpha + \beta) \pm \sqrt{(\alpha - \beta)^2}}{2\alpha\beta}$$
$$x = \frac{-(\alpha + \beta) \pm (\alpha - \beta)}{2\alpha\beta}$$

Let us compute the two roots:

1. **First root (using $+$)**:

$$x_1 = \frac{-\alpha - \beta + \alpha - \beta}{2\alpha\beta} = \frac{-2\beta}{2\alpha\beta} = -\frac{1}{\alpha}$$

2. **Second root (using $-$)**:

$$x_2 = \frac{-\alpha - \beta - (\alpha - \beta)}{2\alpha\beta} = \frac{-2\alpha}{2\alpha\beta} = -\frac{1}{\beta}$$

Therefore, the roots of the equation $nx^2 - mx + 1 = 0$ in terms of $\alpha$ and $\beta$ are:

$$-\frac{1}{\alpha}, \quad -\frac{1}{\beta}$$

*Note: Alternatively, we can divide the original equation $x^2 + mx + n = 0$ by $x^2$ and substitute $u = -1/x$ to reach the second equation directly, which is a very elegant and clean alternative method.*