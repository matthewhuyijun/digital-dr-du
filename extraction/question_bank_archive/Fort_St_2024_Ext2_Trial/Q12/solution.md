## Fort Street 2024 Ext2 — Q12 Solution

**Source scenario:** Scenario A — Typed worked solutions transcribed from official Fort Street 2024 solution booklet scans (solution_pages 29–34).

---

### Part (a)(i) — Partial fractions [2 marks]

Multiply both sides by $(x+2)(x^2+1)$:
$$1 - 2x = A(x^2+1) + (Bx+C)(x+2)$$

**Let $x = -2$:**
$$1 + 4 = A(4+1) \implies 5 = 5A \implies \boxed{A = 1}$$

**Compare $x^2$ coefficients:**
$$0 = A + B \implies \boxed{B = -1}$$

**Let $x = 0$:**
$$1 = A(1) + C(2) = 1 + 2C \implies \boxed{C = 0}$$

Therefore:
$$\frac{1-2x}{(x+2)(x^2+1)} = \frac{1}{x+2} + \frac{-x}{x^2+1}$$

---

### Part (a)(ii) — Hence integrate [2 marks]

$$\int \frac{1-2x}{(x+2)(x^2+1)}\,dx = \int \frac{1}{x+2}\,dx - \int \frac{x}{x^2+1}\,dx$$

$$= \ln|x+2| - \frac{1}{2}\ln(x^2+1) + C$$

$$= \boxed{\ln|x+2| - \frac{1}{2}\ln(x^2+1) + C}$$

---

### Part (b) — Show lines $\ell_1, \ell_2$ are skew [3 marks]

**Express $\ell_1$ in parametric form.** Since $x = y = z = \lambda$:
$$\ell_1:\; \mathbf{r} = \lambda\begin{pmatrix}1\\1\\1\end{pmatrix}$$

**Direction vectors:**
$$\mathbf{d}_1 = \begin{pmatrix}1\\1\\1\end{pmatrix}, \quad \mathbf{d}_2 = \begin{pmatrix}1\\-2\\1\end{pmatrix}$$

Since $\mathbf{d}_1 \neq k\mathbf{d}_2$ for any scalar $k$, **the lines are not parallel**. ✓

**Test for intersection.** Set $\lambda\begin{pmatrix}1\\1\\1\end{pmatrix} = \begin{pmatrix}t\\3-2t\\2+t\end{pmatrix}$:

- From component 1: $\lambda = t$ — call this ①
- From component 2: $\lambda = 3 - 2t$ — call this ②
- From component 3: $\lambda = 2 + t$ — call this ③

From ① and ②: $t = 3 - 2t \Rightarrow 3t = 3 \Rightarrow t = 1$, so $\lambda = 1$.

Check in ③: LHS $= \lambda = 1$, RHS $= 2 + t = 3$. **LHS $\neq$ RHS.** ✗

The system is inconsistent, so **the lines do not intersect**.

Since $\ell_1$ and $\ell_2$ are neither parallel nor intersecting, they are **skew**. $\square$

---

### Part (c)(i) — All roots of P(z) [3 marks]

Since all coefficients of $P(z)$ are real and $3+i$ is a root, $3-i$ is also a root.

Let the four roots be $3+i$, $3-i$, $\alpha$, $\beta$.

**Sum of roots** $= 8$ (from $-(-8)/1 = 8$):
$$(3+i)+(3-i)+\alpha+\beta = 8 \implies 6 + \alpha + \beta = 8 \implies \alpha + \beta = 2 \quad \text{①}$$

**Product of roots** $= -80$ (from $(-80)/1 = -80$, noting the constant term):
$$(3+i)(3-i)\cdot\alpha\beta = -80 \implies (9+1)\alpha\beta = -80 \implies \alpha\beta = -8 \quad \text{②}$$

From ① and ②: $\alpha$ and $\beta$ satisfy $u^2 - 2u - 8 = 0$, i.e., $(u-4)(u+2) = 0$.

$$\alpha = 4, \quad \beta = -2$$

**All four roots: $3+i,\; 3-i,\; 4,\; -2$**

---

### Part (c)(ii) — Product of two real quadratic factors [1 mark]

Group the complex conjugate pair and the real roots:
$$(z-(3+i))(z-(3-i)) = (z-3)^2 + 1 = z^2 - 6z + 10$$

$$(z-4)(z+2) = z^2 - 2z - 8$$

$$\boxed{P(z) = (z^2 - 6z + 10)(z^2 - 2z - 8)}$$

---

### Part (d) — Weierstrass $t$-substitution integral [4 marks]

**Set up.** Let $t = \tan\dfrac{x}{2}$. Then:
$$\cos x = \frac{1-t^2}{1+t^2}, \quad dx = \frac{2\,dt}{1+t^2}$$

**Change limits:**
- $x = 0 \Rightarrow t = 0$
- $x = \dfrac{\pi}{3} \Rightarrow t = \tan\dfrac{\pi}{6} = \dfrac{1}{\sqrt{3}}$

**Transform the integrand:**
$$\frac{1}{4 + 5\cos x} \cdot \frac{2\,dt}{1+t^2} = \frac{1}{4 + 5\cdot\dfrac{1-t^2}{1+t^2}} \cdot \frac{2\,dt}{1+t^2}$$
$$= \frac{(1+t^2)}{4(1+t^2) + 5(1-t^2)} \cdot 2\,dt = \frac{2\,dt}{4 + 4t^2 + 5 - 5t^2} = \frac{2\,dt}{9 - t^2}$$

**Partial fractions:**
$$\frac{2}{9 - t^2} = \frac{2}{(3+t)(3-t)} = \frac{A}{3+t} + \frac{B}{3-t}$$

Let $t = 3$: $2 = B \cdot 6 \Rightarrow B = \dfrac{1}{6}$. Let $t = -3$: $2 = A \cdot 6 \Rightarrow A = \dfrac{1}{6}$.

**Integrate:**
$$I = \int_0^{1/\sqrt{3}} \frac{2\,dt}{9-t^2} = \frac{1}{6}\int_0^{1/\sqrt{3}} \left(\frac{1}{3+t} + \frac{1}{3-t}\right)dt$$

$$= \frac{1}{6}\Big[\ln|3+t| - \ln|3-t|\Big]_0^{1/\sqrt{3}} = \frac{1}{3}\Big[\ln\!\left|\frac{3+t}{3-t}\right|\Big]_0^{1/\sqrt{3}}$$

$$= \frac{1}{3}\left(\ln\frac{3 + \frac{1}{\sqrt{3}}}{3 - \frac{1}{\sqrt{3}}} - \ln 1\right) = \frac{1}{3}\ln\frac{3\sqrt{3}+1}{3\sqrt{3}-1}$$

$$\boxed{I = \frac{1}{3}\ln\!\left(\frac{3\sqrt{3}+1}{3\sqrt{3}-1}\right)}$$
