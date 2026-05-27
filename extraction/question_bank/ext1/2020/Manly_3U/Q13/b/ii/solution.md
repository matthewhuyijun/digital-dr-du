> <br>
> **Note:** The following is a typed transcript of the original solution.
>
> **Method 1 – graphing**
>
> ![Diagram](diagram.png)
>
> From graph
>
> Maximum at $\left( -\frac{4\pi}{3}, 4 \right)$ and $\left( \frac{2\pi}{3}, 4 \right)$
>
> **OPTION 2**
> **Understanding Trig graph approach**
>
> For sine curve — max occurs at
> $\sin \theta = 1$
>
> $\therefore y = 4\sin\left(x - \frac{\pi}{6}\right)$ max at
>
> $\sin\left(x - \frac{\pi}{6}\right) = 1, \ 2\pi \le x \le 2\pi$
>
> $$
> \begin{align*}
> x - \frac{\pi}{6} &= \frac{\pi}{2}, -\frac{3\pi}{2} \\
> x &= \frac{2\pi}{3}, -\frac{4\pi}{3}
> \end{align*}
> $$
>
> $\therefore$ maximum at $\left(\frac{2\pi}{3}, 4\right)$
>
> maximum at $\left(-\frac{4\pi}{3}, 4\right)$
>
> **Calculus approach**
>
> $$
> \begin{align*}
> y &= 4\sin\left(x - \frac{\pi}{6}\right) \\
> \frac{dy}{dx} &= 4\cos\left(x - \frac{\pi}{6}\right) \\
> \frac{d^2y}{dx^2} &= -4\sin\left(x - \frac{\pi}{6}\right)
> \end{align*}
> $$
>
> $$
> \begin{align*}
> 4\cos\left(x - \frac{\pi}{6}\right) &= 0 \\
> x - \frac{\pi}{6} &= \cos^{-1}(0) \\
> x - \frac{\pi}{6} &= \pm \frac{\pi}{2} \text{ or } \frac{3\pi}{2} \\
> x &= \frac{2\pi}{3}, -\frac{\pi}{3}, \frac{5\pi}{3}, -\frac{4\pi}{3}
> \end{align*}
> $$
>
> at $x = \frac{2\pi}{3}$
>
> $$
> \begin{align*}
> \frac{d^2y}{dx^2} &= -4\left(\sin\left(\frac{2\pi}{3} - \frac{\pi}{6}\right)\right) \\
> &= -4 \times 1 \\
> &< 0 \therefore \text{concave down}
> \end{align*}
> $$
>
> $\therefore$ maximum at $\left( \frac{2\pi}{3}, 4 \right)$
>
> at $x = -\frac{4\pi}{3} \implies \frac{d^2y}{dx^2} = -4 < 0$
>
> maximum at $\left( -\frac{4\pi}{3}, 4 \right)$
>
> ### Marking Guidelines
> - **2 marks**: correct solution
> - **1 mark**:
>   - correct ordinate but failure to check nature.
>   - One max only with nature confirmed
