## Fort Street 2024 Ext2 — Q11 Solution

**Source scenario:** Scenario A — Typed worked solutions transcribed from official Fort Street 2024 solution booklet scans (solution_pages 23–28).

---

### Part (a)(i) — Distance between A and B [1 mark]

$$\overrightarrow{AB} = \overrightarrow{OB} - \overrightarrow{OA} = (-1-2)\mathbf{i} + (1-4)\mathbf{j} + (2-(-3))\mathbf{k} = -3\mathbf{i} - 3\mathbf{j} + 5\mathbf{k}$$

$$|AB| = \sqrt{(-3)^2 + (-3)^2 + 5^2} = \sqrt{9 + 9 + 25} = \sqrt{43}$$

$$\boxed{|AB| = \sqrt{43} \text{ units}}$$

---

### Part (a)(ii) — No value of m makes $\overrightarrow{OC} \perp \overrightarrow{OA}$ [2 marks]

If $\overrightarrow{OC} \perp \overrightarrow{OA}$, then $\overrightarrow{OC} \cdot \overrightarrow{OA} = 0$:

$$(m\mathbf{i} + 2\mathbf{j} - m^2\mathbf{k}) \cdot (2\mathbf{i} + 4\mathbf{j} - 3\mathbf{k}) = 0$$
$$2m + 8 + 3m^2 = 0$$
$$3m^2 + 2m + 8 = 0$$

Compute the discriminant:
$$\Delta = 2^2 - 4(3)(8) = 4 - 96 = -92 < 0$$

Since $\Delta < 0$, the quadratic has no real roots. Therefore there is **no real value of $m$** such that $\overrightarrow{OC} \perp \overrightarrow{OA}$. $\square$

---

### Part (b) — Solve $z^2 - (2+6i)z = (5-2i)$ [3 marks]

Rearrange to standard form:
$$z^2 - (2+6i)z - (5-2i) = 0$$

Apply the quadratic formula with $a=1$, $b=-(2+6i)$, $c=-(5-2i)$:
$$\Delta = b^2 - 4ac = (2+6i)^2 + 4(5-2i)$$
$$= (4 + 24i - 36) + 20 - 8i = -12 + 16i$$

**Find $\sqrt{-12 + 16i}$:** Let $\sqrt{-12+16i} = x + iy$.

Then $x^2 - y^2 = -12$ and $2xy = 16$, so $y = \dfrac{8}{x}$.

Also $x^2 + y^2 = \sqrt{(-12)^2 + 16^2} = \sqrt{144 + 256} = \sqrt{400} = 20$.

From $x^2 - y^2 = -12$ and $x^2 + y^2 = 20$: $2x^2 = 8 \Rightarrow x = \pm 2$.

- If $x = 2$: $y = 4$ → $\sqrt{-12+16i} = 2 + 4i$
- If $x = -2$: $y = -4$ → $\sqrt{-12+16i} = -2 - 4i$

**Solve:**
$$z = \frac{(2+6i) \pm (2+4i)}{2}$$

- $z = \frac{(2+6i) + (2+4i)}{2} = \frac{4+10i}{2} = \boxed{2 + 5i}$
- $z = \frac{(2+6i) - (2+4i)}{2} = \frac{0+2i}{2} = \boxed{i}$

---

### Part (c) — Evaluate $\displaystyle\int \frac{\cos^3 x}{\sqrt{\sin x}}\,dx$ [3 marks]

Write $\cos^3 x = (1 - \sin^2 x)\cos x$:
$$\int \frac{(1-\sin^2 x)\cos x}{\sqrt{\sin x}}\,dx = \int \left((\sin x)^{-1/2} - (\sin x)^{3/2}\right)\cos x\,dx$$

Let $u = \sin x$, $du = \cos x\,dx$:
$$= \int \left(u^{-1/2} - u^{3/2}\right)du = \frac{u^{1/2}}{1/2} - \frac{u^{5/2}}{5/2} + C$$

$$= \boxed{2\sqrt{\sin x} - \frac{2}{5}(\sin x)^{5/2} + C}$$

---

### Part (d) — Displacement in terms of v [3 marks]

Given $a = v^3 + 4v$, using $a = v\dfrac{dv}{dx}$:

$$v\,\frac{dv}{dx} = v^3 + 4v \implies \frac{dv}{dx} = v^2 + 4$$

Separate variables:
$$\int_2^v \frac{dv}{v^2 + 4} = \int_0^x dx$$

$$\frac{1}{2}\left[\arctan\frac{v}{2}\right]_2^v = x$$

$$\frac{1}{2}\left(\arctan\frac{v}{2} - \arctan 1\right) = x$$

$$\boxed{x = \frac{1}{2}\arctan\frac{v}{2} - \frac{\pi}{8}}$$

---

### Part (e) — Find k given the modulus condition [3 marks]

**Compute $\dfrac{z_1}{z_2}$:**
$$\frac{z_1}{z_2} = \frac{3-i}{1-2i} \cdot \frac{1+2i}{1+2i} = \frac{3 + 6i - i - 2i^2}{1+4} = \frac{3 + 5i + 2}{5} = \frac{5 + 5i}{5} = 1 + i$$

**Apply the modulus condition** $\left|\dfrac{z_1}{z_2} + k\right| = \sqrt{k+2}$:
$$|(1+i) + k| = \sqrt{k+2}$$
$$|(1+k) + i| = \sqrt{k+2}$$
$$\sqrt{(1+k)^2 + 1} = \sqrt{k+2}$$

Square both sides:
$$(1+k)^2 + 1 = k + 2$$
$$k^2 + 2k + 1 + 1 = k + 2$$
$$k^2 + 2k + 2 = k + 2$$
$$k^2 + k = 0$$
$$k(k+1) = 0$$

$$\boxed{k = 0 \quad \text{or} \quad k = -1}$$

*(Check domain: $\sqrt{k+2}$ requires $k \geq -2$; both values satisfy this.)*
