# Question 15 Solutions

## Part (a)

### (i) Show that $u \sin\theta = 40$ [2 Marks]

With no air resistance, the vertical displacement of a water particle is:
\[ y(t) = -5t^2 + ut \sin\theta \]

Differentiating with respect to $t$ to find the vertical velocity component:
\[ v_y(t) = \dot{y}(t) = -10t + u \sin\theta \]

At maximum height, the vertical velocity is zero ($v_y(t) = 0$):
\[ -10t + u \sin\theta = 0 \implies t = \frac{u \sin\theta}{10} \]

The maximum height is given as 80 m. Substitute $t = \frac{u \sin\theta}{10}$ into $y(t)$:
\[ y_{\max} = -5\left(\frac{u \sin\theta}{10}\right)^2 + u\left(\frac{u \sin\theta}{10}\right) \sin\theta \]
\[ 80 = -\frac{5 u^2 \sin^2\theta}{100} + \frac{u^2 \sin^2\theta}{10} \]
\[ 80 = \frac{u^2 \sin^2\theta}{20} \]
\[ u^2 \sin^2\theta = 1600 \]
Taking the positive square root (since $u > 0$ and $0 < \theta < \pi \implies \sin\theta > 0$):
\[ u \sin\theta = 40 \]

---

### (ii) Show that $y = -5(50 + u \sin\theta) e^{-0.2t} - 50t + 5(50 + u \sin\theta)$ [4 Marks]

With air resistance, the vertical acceleration is:
\[ \ddot{y} = a_y = -10 - 0.2\dot{y} \]

Let $v_y = \dot{y}$. The differential equation is:
\[ \frac{dv_y}{dt} = -10 - 0.2v_y = -0.2(50 + v_y) \]
\[ \frac{dv_y}{50 + v_y} = -0.2 \, dt \]

Integrating both sides with respect to $t$:
\[ \ln(50 + v_y) = -0.2t + C \]

At $t = 0$, the initial vertical velocity is $v_y(0) = u \sin\theta$. Substituting these conditions to find $C$:
\[ \ln(50 + u \sin\theta) = C \]
Thus:
\[ \ln(50 + v_y) = -0.2t + \ln(50 + u \sin\theta) \]
\[ \ln\left(\frac{50 + v_y}{50 + u \sin\theta}\right) = -0.2t \]
\[ \frac{50 + v_y}{50 + u \sin\theta} = e^{-0.2t} \]
\[ v_y(t) = \dot{y}(t) = (50 + u \sin\theta) e^{-0.2t} - 50 \]

Now, integrate $v_y(t)$ with respect to $t$ to find the vertical displacement $y(t)$:
\[ y(t) = \int_0^t v_y(\tau) \, d\tau = \int_0^t \left[ (50 + u \sin\theta) e^{-0.2\tau} - 50 \right] d\tau \]
\[ y(t) = \left[ \frac{50 + u \sin\theta}{-0.2} e^{-0.2\tau} - 50\tau \right]_0^t \]
Since $\frac{1}{-0.2} = -5$:
\[ y(t) = \left[ -5(50 + u \sin\theta) e^{-0.2\tau} - 50\tau \right]_0^t \]
\[ y(t) = \left( -5(50 + u \sin\theta) e^{-0.2t} - 50t \right) - \left( -5(50 + u \sin\theta) e^0 - 0 \right) \]
\[ y(t) = -5(50 + u \sin\theta) e^{-0.2t} - 50t + 5(50 + u \sin\theta) \]
This matches the required formula.

---

### (iii) Show that $y = -5\left( \dot{y} - u \sin\theta - 50 \ln\left( \frac{10 + 0.2\dot{y}}{10 + 0.2 u \sin\theta} \right) \right)$ [3 Marks]

From our expression for velocity in part (ii):
\[ \dot{y} + 50 = (50 + u \sin\theta) e^{-0.2t} \quad \text{--- (Equation 1)} \]
And by taking logs of both sides:
\[ -0.2t = \ln\left(\frac{50 + \dot{y}}{50 + u \sin\theta}\right) \implies t = -5 \ln\left(\frac{50 + \dot{y}}{50 + u \sin\theta}\right) \quad \text{--- (Equation 2)} \]

We can rewrite the fraction inside the logarithm by multiplying the numerator and denominator by $0.2$:
\[ \frac{50 + \dot{y}}{50 + u \sin\theta} = \frac{0.2(50 + \dot{y})}{0.2(50 + u \sin\theta)} = \frac{10 + 0.2\dot{y}}{10 + 0.2 u \sin\theta} \]
So:
\[ t = -5 \ln\left(\frac{10 + 0.2\dot{y}}{10 + 0.2 u \sin\theta}\right) \]

Now, look at the displacement formula from part (ii):
\[ y = -5 \left[ (50 + u \sin\theta) e^{-0.2t} \right] - 50t + 5(50 + u \sin\theta) \]

Substitute Equation 1 for $(50 + u \sin\theta) e^{-0.2t}$ and Equation 2 for $t$:
\[ y = -5(\dot{y} + 50) - 50 \left[ -5 \ln\left(\frac{10 + 0.2\dot{y}}{10 + 0.2 u \sin\theta}\right) \right] + 250 + 5u \sin\theta \]
\[ y = -5\dot{y} - 250 + 250 \ln\left(\frac{10 + 0.2\dot{y}}{10 + 0.2 u \sin\theta}\right) + 250 + 5u \sin\theta \]
\[ y = -5\dot{y} + 5u \sin\theta + 250 \ln\left(\frac{10 + 0.2\dot{y}}{10 + 0.2 u \sin\theta}\right) \]

Factor out $-5$ from the entire expression:
\[ y = -5\left( \dot{y} - u \sin\theta - 50 \ln\left( \frac{10 + 0.2\dot{y}}{10 + 0.2 u \sin\theta} \right) \right) \]
This matches the required formula.

---

### (iv) How high does the water from the hose reach now? [1 Mark]

The maximum height occurs when the vertical velocity is zero ($\dot{y} = 0$).
Using the formula from part (iii), substitute $\dot{y} = 0$:
\[ y_{\max} = -5\left( 0 - u \sin\theta - 50 \ln\left( \frac{10 + 0}{10 + 0.2 u \sin\theta} \right) \right) \]

From part (i), we have $u \sin\theta = 40$:
\[ y_{\max} = -5\left( -40 - 50 \ln\left( \frac{10}{10 + 0.2(40)} \right) \right) \]
\[ y_{\max} = -5\left( -40 - 50 \ln\left( \frac{10}{18} \right) \right) \]
\[ y_{\max} = -5\left( -40 - 50 \ln\left( \frac{5}{9} \right) \right) \]
\[ y_{\max} = 200 + 250 \ln\left(\frac{5}{9}\right) = 200 - 250 \ln(1.8) \]

Evaluate numerically:
\[ y_{\max} = 200 - 250(0.5877866...) \approx 200 - 146.9466 = 53.0533\text{ m} \]

Rounding to the nearest whole number, the maximum height reached by the water is:
\[ 53\text{ metres} \]

---

## Part (b)

### (i) Show that $\int_{0}^{a} f(x) g(x) \, dx = \frac{m}{2} \int_{0}^{a} f(x) \, dx$ [3 Marks]

Let:
\[ I = \int_{0}^{a} f(x) g(x) \, dx \]

Using the substitution $u = a - x \implies dx = -du$:
- When $x = 0$, $u = a$.
- When $x = a$, $u = 0$.

Substitute these into $I$:
\[ I = \int_{a}^{0} f(a-u) g(a-u) \, (-du) \]
\[ I = \int_{0}^{a} f(a-x) g(a-x) \, dx \]

Using the given conditions:
- $f(a-x) = f(x)$
- $g(a-x) = m - g(x)$

Substitute these relations into the integral:
\[ I = \int_{0}^{a} f(x) \big( m - g(x) \big) dx \]
\[ I = m \int_{0}^{a} f(x) \, dx - \int_{0}^{a} f(x) g(x) \, dx \]
\[ I = m \int_{0}^{a} f(x) \, dx - I \]

Add $I$ to both sides:
\[ 2I = m \int_{0}^{a} f(x) \, dx \]
\[ I = \frac{m}{2} \int_{0}^{a} f(x) \, dx \]
Thus:
\[ \int_{0}^{a} f(x) g(x) \, dx = \frac{m}{2} \int_{0}^{a} f(x) \, dx \]

---

### (ii) Evaluate $\int_{0}^{\pi} x \sin x \cos^4 x \, dx$ [3 Marks]

We map this integral to the identity in part (i):
- Interval $[0, a] = [0, \pi] \implies a = \pi$
- $g(x) = x$
- $f(x) = \sin x \cos^4 x$

Check the conditions:
1. $g(x) + g(a-x) = x + (\pi - x) = \pi \implies m = \pi$
2. Check $f(a-x) = f(\pi - x)$:
   \[ f(\pi - x) = \sin(\pi - x) \cos^4(\pi - x) \]
   Since $\sin(\pi - x) = \sin x$ and $\cos(\pi - x) = -\cos x$:
   \[ f(\pi - x) = \sin x (-\cos x)^4 = \sin x \cos^4 x = f(x) \]
   Both conditions are satisfied!

Now apply the identity from part (i):
\[ \int_{0}^{\pi} x \sin x \cos^4 x \, dx = \frac{\pi}{2} \int_{0}^{\pi} \sin x \cos^4 x \, dx \]

Evaluate the integral on the right:
Let $u = \cos x \implies du = -\sin x \, dx$:
- When $x = 0$, $u = 1$.
- When $x = \pi$, $u = -1$.
\[ \int_{0}^{\pi} \sin x \cos^4 x \, dx = \int_{1}^{-1} u^4 \, (-du) = \int_{-1}^{1} u^4 \, du \]
Since $u^4$ is an even function:
\[ = 2 \int_{0}^{1} u^4 \, du = 2 \left[ \frac{u^5}{5} \right]_0^1 = \frac{2}{5} \]

Multiply by the coefficient $\frac{\pi}{2}$:
\[ \int_{0}^{\pi} x \sin x \cos^4 x \, dx = \frac{\pi}{2} \left( \frac{2}{5} \right) = \frac{\pi}{5} \]
