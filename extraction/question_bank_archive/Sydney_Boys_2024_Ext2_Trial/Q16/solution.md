# Question 16 Solutions

## Part (a)

### (i) Show that $I_n = -1 + n I_{n-1}$ for $n \ge 1$ [2 Marks]

Given:
\[ I_n = \int_{0}^{1} (1-x)^n e^x \, dx \]

Evaluate using integration by parts, where $\int u \, dv = uv - \int v \, du$:
- Let $u = (1-x)^n \implies du = -n(1-x)^{n-1} \, dx$
- Let $dv = e^x \, dx \implies v = e^x$

Thus:
\[ I_n = \Big[ (1-x)^n e^x \Big]_0^1 - \int_{0}^{1} e^x \Big( -n(1-x)^{n-1} \Big) \, dx \]
\[ I_n = \Big( (1-1)^n e^1 - (1-0)^n e^0 \Big) + n \int_{0}^{1} (1-x)^{n-1} e^x \, dx \]
Since $e^0 = 1$ and $(1-1)^n = 0$ for $n \ge 1$:
\[ I_n = -1 + n I_{n-1} \]
This is the required reduction formula.

---

### (ii) Evaluate $\int_{0}^{1} (1-x)^3 e^x \, dx$ [2 Marks]

We want to evaluate $I_3$. Using our reduction formula repeatedly:
First, compute the base case $I_0$:
\[ I_0 = \int_{0}^{1} e^x \, dx = \Big[ e^x \Big]_0^1 = e - 1 \]

Now apply the recurrence:
- For $n = 1$:
  \[ I_1 = -1 + 1 I_0 = -1 + (e - 1) = e - 2 \]
- For $n = 2$:
  \[ I_2 = -1 + 2 I_1 = -1 + 2(e - 2) = 2e - 5 \]
- For $n = 3$:
  \[ I_3 = -1 + 3 I_2 = -1 + 3(2e - 5) = 6e - 16 \]

Thus:
\[ \int_{0}^{1} (1-x)^3 e^x \, dx = 6e - 16 \]

---

## Part (b)

### (i) Prove that $\int_{0}^{a} f(a-x) \, dx = \int_{0}^{a} f(x) \, dx$ [1 Mark]

Let $I = \int_{0}^{a} f(a-x) \, dx$.
Using the substitution $u = a - x \implies dx = -du$:
- When $x = 0$, $u = a$.
- When $x = a$, $u = 0$.

Substitute these into $I$:
\[ I = \int_{a}^{0} f(u) \, (-du) = \int_{0}^{a} f(u) \, du \]
Since the variable of integration is a dummy variable, we can replace $u$ with $x$:
\[ I = \int_{0}^{a} f(x) \, dx \]
Thus:
\[ \int_{0}^{a} f(a-x) \, dx = \int_{0}^{a} f(x) \, dx \]

---

### (ii) Hence or otherwise, evaluate $\int_{0}^{2\pi} x |\cos x| \, dx$ [3 Marks]

Let:
\[ I = \int_{0}^{2\pi} x |\cos x| \, dx \]

Apply the identity from part (i) with $a = 2\pi$ and $f(x) = x |\cos x|$:
\[ I = \int_{0}^{2\pi} (2\pi - x) |\cos(2\pi - x)| \, dx \]
Since $\cos(2\pi - x) = \cos x$:
\[ I = \int_{0}^{2\pi} (2\pi - x) |\cos x| \, dx \]
\[ I = 2\pi \int_{0}^{2\pi} |\cos x| \, dx - \int_{0}^{2\pi} x |\cos x| \, dx \]
\[ I = 2\pi \int_{0}^{2\pi} |\cos x| \, dx - I \]

Add $I$ to both sides:
\[ 2I = 2\pi \int_{0}^{2\pi} |\cos x| \, dx \implies I = \pi \int_{0}^{2\pi} |\cos x| \, dx \]

Since $|\cos x|$ is periodic with period $\pi$, we can simplify the integral:
\[ \int_{0}^{2\pi} |\cos x| \, dx = 2 \int_{0}^{\pi} |\cos x| \, dx \]
On the interval $[0, \pi]$, we split the integral at $\pi/2$:
\[ \int_{0}^{\pi} |\cos x| \, dx = \int_{0}^{\pi/2} \cos x \, dx + \int_{\pi/2}^{\pi} (-\cos x) \, dx \]
\[ = \Big[ \sin x \Big]_0^{\pi/2} - \Big[ \sin x \Big]_{\pi/2}^{\pi} \]
\[ = (1 - 0) - (0 - 1) = 2 \]

So:
\[ \int_{0}^{2\pi} |\cos x| \, dx = 2 \times 2 = 4 \]

Thus:
\[ I = \pi \times 4 = 4\pi \]

---

## Part (c)

### (i) Prove that $\sum_{k=1}^{n-1} \sin\frac{k\pi}{n} = \cot\frac{\pi}{2n}$ [2 Marks]

Let:
\[ S = \sum_{k=1}^{n-1} \sin\frac{k\pi}{n} \]

We know that $\sin\theta = \operatorname{Im}(e^{i\theta})$, so:
\[ S = \operatorname{Im}\left( \sum_{k=1}^{n-1} e^{i \frac{k\pi}{n}} \right) \]

Let $z = e^{i \frac{\pi}{n}}$. The sum is a geometric series:
\[ \sum_{k=1}^{n-1} z^k = z \left( \frac{z^{n-1} - 1}{z - 1} \right) = \frac{z^n - z}{z - 1} \]

Since $z^n = (e^{i \frac{\pi}{n}})^n = e^{i\pi} = -1$:
\[ \frac{z^n - z}{z - 1} = \frac{-1 - z}{z - 1} = \frac{z + 1}{1 - z} \]

Substitute $z = e^{i \frac{\pi}{n}}$ back into the expression:
\[ \frac{e^{i \frac{\pi}{n}} + 1}{1 - e^{i \frac{\pi}{n}}} = \frac{e^{i \frac{\pi}{2n}} \left( e^{i \frac{\pi}{2n}} + e^{-i \frac{\pi}{2n}} \right)}{e^{i \frac{\pi}{2n}} \left( e^{-i \frac{\pi}{2n}} - e^{i \frac{\pi}{2n}} \right)} \]
\[ = \frac{2 \cos\frac{\pi}{2n}}{-2i \sin\frac{\pi}{2n}} = i \cot\frac{\pi}{2n} \]

Taking the imaginary part:
\[ S = \operatorname{Im}\left( i \cot\frac{\pi}{2n} \right) = \cot\frac{\pi}{2n} \]
Thus:
\[ \sum_{k=1}^{n-1} \sin\frac{k\pi}{n} = \cot\frac{\pi}{2n} \]

---

### (ii) Prove that $\sum_{k=1}^{n-1} |\alpha^k - 1| = 2 \cot\frac{\pi}{2n}$ [4 Marks]

We are given $\alpha = \cos\frac{2\pi}{n} + i \sin\frac{2\pi}{n} = e^{i \frac{2\pi}{n}}$.
So:
\[ \alpha^k = e^{i \frac{2k\pi}{n}} \]

Now let's compute $|\alpha^k - 1|$:
\[ |\alpha^k - 1| = \left| e^{i \frac{2k\pi}{n}} - 1 \right| = \left| e^{i \frac{k\pi}{n}} \left( e^{i \frac{k\pi}{n}} - e^{-i \frac{k\pi}{n}} \right) \right| \]
Since $|e^{i \frac{k\pi}{n}}| = 1$:
\[ = \left| 2i \sin\frac{k\pi}{n} \right| = 2 \left| \sin\frac{k\pi}{n} \right| \]

Since $1 \le k \le n-1$, the angle $\frac{k\pi}{n}$ lies in the interval $(0, \pi)$, where the sine function is positive:
\[ \sin\frac{k\pi}{n} > 0 \]
Therefore:
\[ |\alpha^k - 1| = 2 \sin\frac{k\pi}{n} \]

Summing this expression from $k = 1$ to $n-1$:
\[ \sum_{k=1}^{n-1} |\alpha^k - 1| = 2 \sum_{k=1}^{n-1} \sin\frac{k\pi}{n} \]

Using the identity proved in part (i):
\[ \sum_{k=1}^{n-1} |\alpha^k - 1| = 2 \cot\frac{\pi}{2n} \]
The identity is proven.
