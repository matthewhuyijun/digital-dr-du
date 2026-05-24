# Question 13 Solutions

## Part (a)

### (i) Show that the particle comes to rest when $t = \frac{1}{5}(1 - e^{-2})$ [2 Marks]

Given the acceleration:
\[ a = \frac{dv}{dt} = -5e^v \]
We can write this as:
\[ \frac{dt}{dv} = -\frac{1}{5}e^{-v} \]

Integrating both sides with respect to $v$, from the initial velocity $v = 2$ at $t = 0$ to a velocity $v$ at time $t$:
\[ t = \int_{2}^{v} -\frac{1}{5}e^{-v} \, dv \]
\[ t = \left[ \frac{1}{5}e^{-v} \right]_2^v = \frac{1}{5}\left(e^{-v} - e^{-2}\right) \]

The particle comes to rest when its velocity $v = 0$. Substituting $v = 0$ into our expression for $t$:
\[ t = \frac{1}{5}\left(e^0 - e^{-2}\right) = \frac{1}{5}\left(1 - e^{-2}\right)\text{ seconds} \]

---

### (ii) Show that the particle stops when $x = \frac{1}{5}(1 - 3e^{-2})$ [3 Marks]

Using the alternative form of acceleration $a = v \frac{dv}{dx}$:
\[ v \frac{dv}{dx} = -5e^v \implies \frac{dx}{dv} = -\frac{1}{5}ve^{-v} \]

Integrating with respect to $v$, from the initial condition $x = 0$ at $v = 2$ to $x$ at velocity $v$:
\[ x = \int_{2}^{v} -\frac{1}{5}ve^{-v} \, dv \]

Evaluate this using integration by parts, where $\int w z' \, dv = w z - \int w' z \, dv$:
- Let $w = v \implies w' = 1$
- Let $z' = e^{-v} \implies z = -e^{-v}$

Thus:
\[ \int ve^{-v} \, dv = -ve^{-v} - \int -e^{-v} \, dv = -ve^{-v} - e^{-v} = -e^{-v}(v + 1) \]

So the expression for displacement $x$ is:
\[ x = -\frac{1}{5} \Big[ -e^{-v}(v + 1) \Big]_2^v = \frac{1}{5} \Big[ e^{-v}(v + 1) \Big]_2^v \]
\[ x = \frac{1}{5} \left( e^{-v}(v + 1) - e^{-2}(2 + 1) \right) = \frac{1}{5} \left( (v + 1)e^{-v} - 3e^{-2} \right) \]

The particle stops when $v = 0$. Substituting $v = 0$:
\[ x = \frac{1}{5} \left( (0 + 1)e^0 - 3e^{-2} \right) = \frac{1}{5}\left(1 - 3e^{-2}\right)\text{ metres} \]

---

### (iii) Describe the motion [1 Mark]

Since $e^v > 0$ for all real $v$, the acceleration $a = -5e^v < 0$ is always negative. 
- The particle starts at the origin $x = 0$ with a positive velocity of $v = 2$ m/s.
- It moves in the positive $x$-direction while decelerating continuously until it comes to rest ($v = 0$) at $x = \frac{1}{5}(1 - 3e^{-2})$ m at time $t = \frac{1}{5}(1 - e^{-2})$ s.
- At $v = 0$, the acceleration is $a = -5e^0 = -5$ m/s$^2 < 0$. Therefore, the particle immediately reverses direction and begins moving in the negative $x$-direction.
- As it moves in the negative direction, $v$ becomes increasingly negative, which means $e^v \to 0$ and the acceleration $a \to 0^{-}$. Thus, the particle continues to speed up in the negative direction indefinitely, asymptotically approaching a constant velocity (terminal velocity).

---

## Part (b)

### (i) Prove by mathematical induction that $a_n = \frac{9}{4} - \frac{1}{n} - 2^{-n+1}$ for all $n \ge 1$ [3 Marks]

Given $a_1 = \frac{1}{4}$ and $a_{n+1} = a_n + \frac{1}{n(n+1)} + 2^{-n}$ for $n \ge 1$.

**Base Case:** Show the formula holds for $n = 1$:
\[ \text{LHS} = a_1 = \frac{1}{4} \]
\[ \text{RHS} = \frac{9}{4} - \frac{1}{1} - 2^{-1+1} = \frac{9}{4} - 1 - 2^0 = \frac{9}{4} - 2 = \frac{1}{4} \]
Since $\text{LHS} = \text{RHS}$, the base case is true.

**Induction Hypothesis:** Assume the statement is true for $n = k$, i.e.:
\[ a_k = \frac{9}{4} - \frac{1}{k} - 2^{-k+1} \]

**Inductive Step:** Show the statement holds for $n = k + 1$, i.e., prove:
\[ a_{k+1} = \frac{9}{4} - \frac{1}{k+1} - 2^{-k} \]

Using the given recurrence relation:
\[ a_{k+1} = a_k + \frac{1}{k(k+1)} + 2^{-k} \]

Substitute the induction hypothesis:
\[ a_{k+1} = \left( \frac{9}{4} - \frac{1}{k} - 2^{-k+1} \right) + \frac{1}{k(k+1)} + 2^{-k} \]
\[ = \frac{9}{4} - \left(\frac{1}{k} - \frac{1}{k(k+1)}\right) - 2 \cdot 2^{-k} + 2^{-k} \]

Simplify the fraction:
\[ \frac{1}{k} - \frac{1}{k(k+1)} = \frac{k+1 - 1}{k(k+1)} = \frac{k}{k(k+1)} = \frac{1}{k+1} \]

Combine the powers of 2:
\[ -2 \cdot 2^{-k} + 2^{-k} = -2^{-k} \]

Substitute these back:
\[ a_{k+1} = \frac{9}{4} - \frac{1}{k+1} - 2^{-k} \]
This is exactly the statement for $n = k+1$.

Hence, by the principle of mathematical induction, the formula holds for all positive integers $n \ge 1$.

---

### (ii) Show that $a_n < \frac{9}{4}$ for all $n \ge 1$ [1 Mark]

From part (i):
\[ a_n = \frac{9}{4} - \left( \frac{1}{n} + 2^{-n+1} \right) \]
Since $n \ge 1$:
\[ \frac{1}{n} > 0 \quad \text{and} \quad 2^{-n+1} > 0 \implies \frac{1}{n} + 2^{-n+1} > 0 \]
Therefore:
\[ a_n = \frac{9}{4} - (\text{positive quantity}) < \frac{9}{4} \]
Thus, $a_n < \frac{9}{4}$ for all $n \ge 1$.

---

## Part (c)

### (i) Show that $v^2 = n^2(A^2 - x^2)$ satisfies $\frac{dv}{dt} = -n^2 x$ [1 Mark]

Given:
\[ v^2 = n^2(A^2 - x^2) \implies \frac{1}{2}v^2 = \frac{1}{2}n^2(A^2 - x^2) \]

We know that acceleration $a = \frac{dv}{dt}$ can be written as $a = \frac{d}{dx}\left(\frac{1}{2}v^2\right)$:
\[ a = \frac{d}{dx}\left( \frac{1}{2}n^2(A^2 - x^2) \right) \]
\[ a = \frac{1}{2}n^2 \frac{d}{dx}(A^2 - x^2) = \frac{1}{2}n^2 (-2x) = -n^2 x \]

Since $a = \frac{dv}{dt}$, we have:
\[ \frac{dv}{dt} = -n^2 x \]
Thus, the equation $v^2 = n^2(A^2 - x^2)$ satisfies the equation of motion.

---

### (ii) Find the first time that the particle's speed is half its maximum speed [4 Marks]

Since $\frac{dv}{dt} = -n^2 x$, the particle is undergoing simple harmonic motion centered at $x = 0$ with angular frequency $n$.
Since the particle is initially at the origin at $t=0$, its displacement can be modeled as:
\[ x(t) = A \sin(nt) \]

Differentiating with respect to $t$ to find the velocity:
\[ v(t) = \dot{x}(t) = An \cos(nt) \]

The maximum speed occurs when $\cos(nt) = \pm 1$, which gives:
\[ v_{\max} = An \]

We want to find the first time $t > 0$ when the speed is half of its maximum speed:
\[ |v(t)| = \frac{1}{2} v_{\max} \implies |An \cos(nt)| = \frac{1}{2} An \]
\[ |\cos(nt)| = \frac{1}{2} \implies \cos(nt) = \pm \frac{1}{2} \]

For the first occurrence ($t > 0$):
\[ nt = \frac{\pi}{3} \implies t = \frac{\pi}{3n}\text{ seconds} \]
