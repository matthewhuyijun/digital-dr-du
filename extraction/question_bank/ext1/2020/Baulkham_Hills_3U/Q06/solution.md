Let $u = \frac{2}{x} = 2x^{-1}$. Then $\frac{du}{dx} = -2x^{-2} = -\frac{2}{x^2}$.

We have $y = \sin^{-1}(u)$. By the chain rule:

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx} = \frac{1}{\sqrt{1-u^2}} \cdot \left(-\frac{2}{x^2}\right)$$
$$\frac{dy}{dx} = \frac{1}{\sqrt{1 - \left(\frac{2}{x}\right)^2}} \cdot \left(-\frac{2}{x^2}\right) = \frac{1}{\sqrt{1 - \frac{4}{x^2}}} \cdot \left(-\frac{2}{x^2}\right)$$
$$\frac{dy}{dx} = \frac{1}{\frac{\sqrt{x^2-4}}{|x|}} \cdot \left(-\frac{2}{x^2}\right)$$

For $x > 2$ (the domain of $\sin^{-1}(2/x)$ is $|x| \ge 2$), we have $|x| = x$. Thus:

$$\frac{dy}{dx} = \frac{x}{\sqrt{x^2-4}} \cdot \left(-\frac{2}{x^2}\right) = \frac{-2}{x\sqrt{x^2-4}}$$

Hence, the correct option is **A**.