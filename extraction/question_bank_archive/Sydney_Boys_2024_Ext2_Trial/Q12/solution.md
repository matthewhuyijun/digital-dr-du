# Question 12 Solutions

## Part (a)

### (i) Express $\frac{3x+7}{(x+1)(x+2)(x+3)}$ in partial fractions [3 Marks]

Let:
\[ \frac{3x+7}{(x+1)(x+2)(x+3)} = \frac{A}{x+1} + \frac{B}{x+2} + \frac{C}{x+3} \]
Multiplying through by the common denominator:
\[ 3x+7 = A(x+2)(x+3) + B(x+1)(x+3) + C(x+1)(x+2) \]

Use the cover-up method:
- Let $x = -1$:
  \[ 3(-1) + 7 = A(-1+2)(-1+3) \implies 4 = 2A \implies A = 2 \]
- Let $x = -2$:
  \[ 3(-2) + 7 = B(-2+1)(-2+3) \implies 1 = -B \implies B = -1 \]
- Let $x = -3$:
  \[ 3(-3) + 7 = C(-3+1)(-3+2) \implies -2 = 2C \implies C = -1 \]

Thus, the partial fraction decomposition is:
\[ \frac{3x+7}{(x+1)(x+2)(x+3)} = \frac{2}{x+1} - \frac{1}{x+2} - \frac{1}{x+3} \]

---

### (ii) Prove that $\int_{0}^{1} \frac{3x+7}{(x+1)(x+2)(x+3)} \, dx = \ln 2$ [3 Marks]

Using the partial fractions from part (i):
\[ \int_{0}^{1} \frac{3x+7}{(x+1)(x+2)(x+3)} \, dx = \int_{0}^{1} \left( \frac{2}{x+1} - \frac{1}{x+2} - \frac{1}{x+3} \right) dx \]
\[ = \Big[ 2\ln|x+1| - \ln|x+2| - \ln|x+3| \Big]_0^1 \]
\[ = (2\ln 2 - \ln 3 - \ln 4) - (2\ln 1 - \ln 2 - \ln 3) \]
Since $\ln 1 = 0$ and $\ln 4 = 2\ln 2$:
\[ = (2\ln 2 - \ln 3 - 2\ln 2) - (0 - \ln 2 - \ln 3) \]
\[ = -\ln 3 + \ln 2 + \ln 3 = \ln 2 \]

---

## Part (b)

### Show that $\frac{\omega^2}{1 + \omega^2} = -\frac{1}{\omega^2}$ [2 Marks]

Since $\omega$ is a non-real root of $z^3 = 1$:
\[ \omega^3 = 1 \]
This can be factored as:
\[ (\omega - 1)(\omega^2 + \omega + 1) = 0 \]
Since $\omega$ is non-real, $\omega \neq 1$, which implies:
\[ \omega^2 + \omega + 1 = 0 \implies 1 + \omega^2 = -\omega \]

Substitute this into the left-hand side of the identity:
\[ \text{LHS} = \frac{\omega^2}{1 + \omega^2} = \frac{\omega^2}{-\omega} = -\omega \]

Now, look at the right-hand side. Since $\omega^3 = 1$, we have:
\[ \omega = \frac{1}{\omega^2} \]
Therefore:
\[ \text{RHS} = -\frac{1}{\omega^2} = -\omega \]

Since $\text{LHS} = \text{RHS} = -\omega$, the identity is proven:
\[ \frac{\omega^2}{1 + \omega^2} = -\frac{1}{\omega^2} \]

---

## Part (c)

### (i) Show that the speed at time $t = \frac{1}{3k}$ is $v = \frac{g}{3k}$ m/s [2 Marks]

Before the parachute opens, the device is falling freely under gravity with negligible air resistance.
The equation of motion is:
\[ a = \frac{dv}{dt} = g \]
Integrating with respect to $t$, with initial condition $v(0) = 0$ (dropped from rest):
\[ v(t) = gt \]
At $t = \frac{1}{3k}$ seconds, the speed of the device is:
\[ v\left(\frac{1}{3k}\right) = g \left(\frac{1}{3k}\right) = \frac{g}{3k}\text{ m/s} \]

---

### (ii) Show that $v(t) = \frac{g}{k} \left( 1 - \frac{2}{3} e^{\frac{1}{3} - kt} \right)$ for $t \ge \frac{1}{3k}$ [3 Marks]

After the parachute opens ($t \ge T = \frac{1}{3k}$), the forces acting on the mass are gravity (downwards) and parachute air resistance (upwards).
Taking downwards as positive:
\[ m \frac{dv}{dt} = mg - mkv \implies \frac{dv}{dt} = g - kv \]
Separating variables and integrating from $t_1 = T = \frac{1}{3k}$ to $t$ (where the corresponding speed changes from $v_1 = \frac{g}{3k}$ to $v$):
\[ \int_{v_1}^{v} \frac{dv}{g - kv} = \int_{T}^{t} dt \]
\[ \left[ -\frac{1}{k} \ln|g - kv| \right]_{v_1}^{v} = t - T \]
\[ \ln\left( \frac{g - kv}{g - kv_1} \right) = -k(t - T) \]
\[ g - kv = (g - kv_1) e^{-k(t - T)} \]

Substitute $v_1 = \frac{g}{3k}$ and $T = \frac{1}{3k}$:
\[ g - kv_1 = g - k\left(\frac{g}{3k}\right) = g - \frac{g}{3} = \frac{2g}{3} \]
So:
\[ g - kv = \frac{2g}{3} e^{-k\left(t - \frac{1}{3k}\right)} = \frac{2g}{3} e^{\frac{1}{3} - kt} \]
\[ kv = g - \frac{2g}{3} e^{\frac{1}{3} - kt} \]
\[ v(t) = \frac{g}{k} \left( 1 - \frac{2}{3} e^{\frac{1}{3} - kt} \right) \]

---

### (iii) Find the time taken to reach the ground, in terms of $k$ [1 Mark]

The device lands with a speed of $v_{\text{land}} = \frac{5g}{6k}$ m/s.
Set $v(t) = v_{\text{land}}$ and solve for $t$:
\[ \frac{g}{k} \left( 1 - \frac{2}{3} e^{\frac{1}{3} - kt} \right) = \frac{5g}{6k} \]
\[ 1 - \frac{2}{3} e^{\frac{1}{3} - kt} = \frac{5}{6} \]
\[ \frac{2}{3} e^{\frac{1}{3} - kt} = \frac{1}{6} \]
\[ e^{\frac{1}{3} - kt} = \frac{1}{4} \]
Taking the natural logarithm of both sides:
\[ \frac{1}{3} - kt = \ln\left(\frac{1}{4}\right) = -2\ln 2 \]
\[ kt = \frac{1}{3} + 2\ln 2 = \frac{1 + 6\ln 2}{3} \]
\[ t = \frac{1 + 6\ln 2}{3k} \]
 Thus, the total time taken to reach the ground is:
\[ t = \frac{1 + 6\ln 2}{3k}\text{ seconds} \]
