## Fort Street 2024 Ext2 — Q06 Solution

**Source scenario:** Scenario B — Official solution is handwritten in scanned booklet; typed worked solution generated from first principles.

**Correct Answer: (C) $\operatorname{Im}(z^4) < 0$**

---

### Worked Solution

**Determine the range of $\arg(z)$:**

Since $z = a + ib$ with $0 < a < b$, both $a > 0$ and $b > 0$, so $z$ lies in Quadrant I.

Moreover, $\tan(\arg z) = \dfrac{b}{a} > 1$ (since $b > a$), which gives:
$$\arg(z) \in \left(\frac{\pi}{4},\, \frac{\pi}{2}\right)$$

**Determine $\arg(z^4)$:**

By De Moivre's theorem, $\arg(z^4) = 4\arg(z)$, so:
$$\arg(z^4) \in \left(4 \cdot \frac{\pi}{4},\, 4 \cdot \frac{\pi}{2}\right) = \left(\pi,\, 2\pi\right)$$

**Determine the imaginary part:**

For $\theta \in (\pi, 2\pi)$, we have $\sin\theta < 0$ (since $\sin$ is negative in the third and fourth quadrants). Therefore:
$$\operatorname{Im}(z^4) = |z|^4 \sin(\arg z^4) < 0$$

This is a strict inequality since the endpoints $\pi$ and $2\pi$ are excluded.

**Why not (A)?** $\operatorname{Re}(z^4) < 0$ fails when $\arg(z^4) \in \left(\frac{3\pi}{2}, 2\pi\right)$ (Quadrant IV), where $\cos > 0$.

**Answer: (C)**

---

*Verified against official Fort Street 2024 solution booklet (solution_page_19.png).*
