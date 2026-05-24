Using the $t$-formula substitutions for $\sin x$ and $\cos x$:

$$\sin x = \frac{2t}{1+t^2}, \quad \cos x = \frac{1-t^2}{1+t^2}$$

Substitute into the equation:

$$\frac{2t}{1+t^2} + \frac{1-t^2}{1+t^2} = -1$$
$$2t + 1 - t^2 = -(1 + t^2)$$
$$2t + 1 - t^2 = -1 - t^2$$
$$2t = -2 \implies t = -1$$

Since $t = \tan \frac{x}{2}$:

$$\tan \frac{x}{2} = -1$$

For the domain $0 \le x \le 2\pi$, we have $0 \le \frac{x}{2} \le \pi$.
In this range, $\tan \theta = -1$ has a solution in the second quadrant:

$$\frac{x}{2} = \frac{3\pi}{4} \implies x = \frac{3\pi}{2}$$

**Boundary Condition Check**:
The $t$-formula substitution is not defined at $x = \pi$ because $\tan\left(\frac{\pi}{2}\right)$ is undefined. We must manually check if $x = \pi$ is a solution:

$$\text{LHS} = \sin\pi + \cos\pi = 0 + (-1) = -1 = \text{RHS}$$

Since it satisfies the original equation, $x = \pi$ is also a valid solution.

Therefore, the solutions in the domain $0 \le x \le 2\pi$ are:

$$x = \pi, \quad x = \frac{3\pi}{2}$$

*Note: Always remember to manually verify boundary points where the t-substitution is undefined.*