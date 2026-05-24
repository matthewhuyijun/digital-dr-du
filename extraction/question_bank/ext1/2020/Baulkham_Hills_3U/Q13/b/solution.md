#### (i)
The acceleration vector is $\mathbf{a}(t) = \ddot{\mathbf{r}}(t) = -10\mathbf{j}$.
Integrating the acceleration vector with respect to time $t$ to find velocity $\mathbf{v}(t)$:

$$\mathbf{v}(t) = \int \mathbf{a}(t) \, dt = \int -10\mathbf{j} \, dt = -10t\mathbf{j} + \mathbf{C}_1$$

We are given the initial velocity $\mathbf{v}(0) = 5\mathbf{i} + 8\mathbf{j}$.
At $t = 0$:

$$\mathbf{v}(0) = -10(0)\mathbf{j} + \mathbf{C}_1 \implies \mathbf{C}_1 = 5\mathbf{i} + 8\mathbf{j}$$

Substitute $\mathbf{C}_1$ back into the velocity expression:

$$\mathbf{v}(t) = -10t\mathbf{j} + 5\mathbf{i} + 8\mathbf{j} = 5\mathbf{i} + (8-10t)\mathbf{j}$$

*(Shown)*

*Note: Using standard kinematics formulas like $\mathbf{v} = \mathbf{u} + \mathbf{a}t$ directly is not sufficient to "show" this result without integration in NESA guidelines.*

#### (ii)
Integrating the velocity vector to find the position vector $\mathbf{r}(t)$:

$$\mathbf{r}(t) = \int \mathbf{v}(t) \, dt = \int \left(5\mathbf{i} + (8-10t)\mathbf{j}\right) \, dt$$
$$\quad = 5t\mathbf{i} + \left(8t - 5t^2\right)\mathbf{j} + \mathbf{C}_2$$

We are given the initial position vector $\mathbf{r}(0) = 21\mathbf{j}$.
At $t = 0$:

$$\mathbf{r}(0) = 5(0)\mathbf{i} + (0 - 0)\mathbf{j} + \mathbf{C}_2 \implies \mathbf{C}_2 = 21\mathbf{j}$$

Substitute $\mathbf{C}_2$ back into the position expression:

$$\mathbf{r}(t) = 5t\mathbf{i} + \left(8t - 5t^2 + 21\right)\mathbf{j}$$

#### (iii)
The maximum height occurs when the vertical component of the velocity is zero:

$$v_y(t) = 8 - 10t = 0 \implies t = 0.8 \text{ seconds}$$

Substitute $t = 0.8$ into the vertical displacement component $y(t)$:

$$\text{Height} = y(0.8) = 8(0.8) - 5(0.8)^2 + 21$$
$$\quad = 6.4 - 5(0.64) + 21$$
$$\quad = 6.4 - 3.2 + 21 = 24.2 \text{ metres}$$

Therefore, the maximum height reached is **24.2 metres**.

#### (iv)
The ball lands at B on the same horizontal level as the origin, meaning $y(t) = 0$:

$$8t - 5t^2 + 21 = 0 \implies 5t^2 - 8t - 21 = 0$$

Factor the quadratic equation:

$$(5t + 7)(t - 3) = 0$$

Since time $t \ge 0$, we have $t = 3$ seconds.
Now find the velocity of the ball at $t = 3$:

$$\mathbf{v}(3) = 5\mathbf{i} + (8 - 10(3))\mathbf{j} = 5\mathbf{i} - 22\mathbf{j}$$

1. **Speed at B**:

$$\text{Speed} = |\mathbf{v}(3)| = \sqrt{5^2 + (-22)^2} = \sqrt{25 + 484} = \sqrt{509} \approx 22.56 \text{ m/s}$$

2. **Angle of impact**:
Let $\phi$ be the acute angle the trajectory makes with the horizontal:

$$\tan \phi = \frac{|v_y(3)|}{v_x(3)} = \frac{22}{5}$$
$$\phi = \tan^{-1}\left(\frac{22}{5}\right) \approx 77.2^\circ \approx 77^\circ$$

Therefore, the ball lands with a speed of **22.56 m/s** at an angle of **$77^\circ$** to the horizontal (downwards).