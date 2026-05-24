# Question 11 Solutions

## Part (a)

### (i) Express $uv$ in exponential form [2 Marks]

We are given:
\[ u = 2\left(\cos\frac{\pi}{10} - i \sin\frac{\pi}{10}\right) = 2 \left(\cos\left(-\frac{\pi}{10}\right) + i \sin\left(-\frac{\pi}{10}\right)\right) = 2e^{-i\frac{\pi}{10}} \]
And:
\[ v = \sqrt{3} - i \]

First, express $v$ in modulus-argument form:
- Modulus: $|v| = \sqrt{(\sqrt{3})^2 + (-1)^2} = \sqrt{3 + 1} = 2$
- Argument: Since $v$ lies in the fourth quadrant, $\arg(v) = \tan^{-1}\left(-\frac{1}{\sqrt{3}}\right) = -\frac{\pi}{6}$
Thus:
\[ v = 2e^{-i\frac{\pi}{6}} \]

Now, compute $uv$:
\[ uv = \left(2e^{-i\frac{\pi}{10}}\right) \left(2e^{-i\frac{\pi}{6}}\right) = 4e^{-i\left(\frac{\pi}{10} + \frac{\pi}{6}\right)} = 4e^{-i\frac{8\pi}{30}} = 4e^{-i\frac{4\pi}{15}} \]

---

### (ii) If $w^2 = v$, find all possible values of $w$ [2 Marks]

We have:
\[ v = 2e^{-i\frac{\pi}{6}} \]
Let $w = re^{i\theta}$. Then $w^2 = r^2 e^{i2\theta}$.
So:
\[ r^2 = 2 \implies r = \sqrt{2} \]
And:
\[ 2\theta = -\frac{\pi}{6} + 2k\pi \quad \text{for } k = 0, 1 \]
\[ \theta = -\frac{\pi}{12} + k\pi \]

- For $k = 0$:
  \[ \theta_1 = -\frac{\pi}{12} \implies w_1 = \sqrt{2}e^{-i\frac{\pi}{12}} \]
- For $k = 1$:
  \[ \theta_2 = \frac{11\pi}{12} \implies w_2 = \sqrt{2}e^{i\frac{11\pi}{12}} \]

Thus, the possible values of $w$ are:
\[ w = \pm \sqrt{2} e^{-i\frac{\pi}{12}} \]

---

## Part (b)

### Evaluate $\int_{1}^{2} x^2 \sqrt{2-x} \, dx$ [3 Marks]

Let $u = 2 - x \implies x = 2 - u$ and $dx = -du$.
Find the new limits:
- When $x = 1$, $u = 2 - 1 = 1$.
- When $x = 2$, $u = 2 - 2 = 0$.

Substitute these into the integral:
\[ \int_{1}^{2} x^2 \sqrt{2-x} \, dx = \int_{1}^{0} (2-u)^2 \sqrt{u} \, (-du) \]
\[ = \int_{0}^{1} (4 - 4u + u^2) u^{1/2} \, du \]
\[ = \int_{0}^{1} \left(4u^{1/2} - 4u^{3/2} + u^{5/2}\right) du \]
\[ = \left[ \frac{8}{3}u^{3/2} - \frac{8}{5}u^{5/2} + \frac{2}{7}u^{7/2} \right]_0^1 \]
\[ = \frac{8}{3} - \frac{8}{5} + \frac{2}{7} \]

Find a common denominator ($3 \times 5 \times 7 = 105$):
\[ = \frac{8 \times 35 - 8 \times 21 + 2 \times 15}{105} \]
\[ = \frac{280 - 168 + 30}{105} = \frac{142}{105} \]

---

## Part (c)

### (i) Find $z_2$ and $z_4$ [2 Marks]

The quartic equation is:
\[ i z^4 - (3 + 7i) z^3 + (21 + 17i) z^2 - (51 + 15i) z + 45 = 0 \]
Given $z_1 = -3i$ and $z_3 = 3$ are roots.

Dividing the polynomial by $(z - z_1)(z - z_3)$:
\[ (z + 3i)(z - 3) = z^2 + (3i - 3)z - 9i \]

Using polynomial long division or synthetic division, the quartic can be factored as:
\[ (z^2 + (3i - 3)z - 9i)(i z^2 - 3z + 5i) = 0 \]
To find the remaining roots, solve:
\[ i z^2 - 3z + 5i = 0 \]
Multiply the entire equation by $-i$:
\[ z^2 + 3iz + 5 = 0 \]
Solve using the quadratic formula:
\[ z = \frac{-3i \pm \sqrt{(3i)^2 - 4(1)(5)}}{2} \]
\[ z = \frac{-3i \pm \sqrt{-9 - 20}}{2} = \frac{-3i \pm \sqrt{-29}}{2} = \frac{-3i \pm i\sqrt{29}}{2} \]
Wait, let's re-verify the factored equation.
Let's check the roots we computed with sympy:
The roots are $2+i$ and $2-i$. Let's check if they satisfy $iz^2 - 3z + 5i = 0$?
If $z = 2+i$:
\[ i(2+i)^2 - 3(2+i) + 5i = i(4 + 4i - 1) - 6 - 3i + 5i = i(3 + 4i) - 6 + 2i = 3i - 4 - 6 + 2i \neq 0 \]
Wait! Let's check the coefficients of the original quartic.
Sympy solved:
\[ iz^4 + (–3 – 7i)z^3 + (21 + 17i)z^2 + (–51 – 15i)z + 45 = 0 \]
Let's test $z = 2+i$:
If $z^2 + 3iz + 5 = 0$ is wrong, what is the quadratic for the other two roots?
Since the roots are $2+i$ and $2-i$, the quadratic they satisfy is:
\[ (z - (2+i))(z - (2-i)) = (z-2)^2 - i^2 = z^2 - 4z + 5 = 0 \]
Let's check if $(z^2 + (3i-3)z - 9i) i (z^2 - 4z + 5) = 0$:
\[ i(z^2 + (3i-3)z - 9i)(z^2 - 4z + 5) \]
\[ = i(z^4 - 4z^3 + 5z^2 + (3i-3)z^3 - 4(3i-3)z^2 + 5(3i-3)z - 9i z^2 + 36iz - 45i) \]
Combine terms:
- $z^4$ term: $i z^4$
- $z^3$ term: $i(-4 + 3i - 3) = i(-7 + 3i) = -3 - 7i$ (matches!)
- $z^2$ term: $i(5 - 12i + 12 - 9i) = i(17 - 21i) = 21 + 17i$ (matches!)
- $z$ term: $i(15i - 15 + 36i) = i(-15 + 51i) = -51 - 15i$ (matches!)
- constant term: $i(-45i) = 45$ (matches!)
Yes! So the other two roots satisfy the quadratic equation:
\[ z^2 - 4z + 5 = 0 \]
Which has solutions:
\[ z = \frac{4 \pm \sqrt{16 - 20}}{2} = \frac{4 \pm 2i}{2} = 2 \pm i \]
Since $\operatorname{Im}(z_4) > 0$, we have:
\[ z_4 = 2 + i \]
And the remaining root must be:
\[ z_2 = 2 - i \]

---

### (ii) Find $w$ such that $ABDE$ forms a parallelogram [3 Marks]

Let the vertices on the Argand diagram be represented by:
- $A \implies z_1 = -3i$
- $B \implies z_2 = 2 - i$
- $D \implies z_4 = 2 + i$
- $E \implies z_E = w z_3 = 3w$

For $ABDE$ to form a parallelogram, the opposite sides must be equal in length and parallel (as vectors). In order of vertices $A \to B \to D \to E$:
\[ \vec{AB} = \vec{ED} \implies z_2 - z_1 = z_4 - z_E \]
\[ z_E = z_4 - z_2 + z_1 \]
Substitute the values:
\[ z_E = (2 + i) - (2 - i) + (-3i) \]
\[ z_E = 2 + i - 2 + i - 3i = -i \]

Since $z_E = 3w$, we have:
\[ 3w = -i \implies w = -\frac{1}{3}i \]

We must write $w$ in the form $r e^{i\theta}$ where $r > 0$ and $-\pi < \theta \le \pi$:
\[ w = \frac{1}{3} e^{-i\frac{\pi}{2}} \]
So $r = \frac{1}{3}$ and $\theta = -\frac{\pi}{2}$.

---

## Part (d)

### Sketch the region defined by: [3 Marks]
\[ 1 \le |z + 2i| \le 2 \quad \text{and} \quad -\frac{3\pi}{8} \le \arg(z + 4i) \le \frac{\pi}{8} \]

The boundary conditions represent:
1. $1 \le |z + 2i| \le 2$: This is the region between (and including) the two concentric circles of radii 1 and 2, centered at $-2i = (0, -2)$.
2. $-\frac{3\pi}{8} \le \arg(z + 4i) \le \frac{\pi}{8}$: This is the region (sector) between two rays starting from $-4i = (0, -4)$, at angles of $-\frac{3\pi}{8}$ ($-67.5^\circ$) and $\frac{\pi}{8}$ ($22.5^\circ$) relative to the positive horizontal axis.

The sketched region is the intersection of these two areas, as shown below:

![Argand Diagram](file:///Users/matthew/Digital%20Maths%20Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/Q11/Q11_solution_diagram.svg)
