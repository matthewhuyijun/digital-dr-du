## Fort Street 2024 Ext2 — Q04 Solution

**Source scenario:** Scenario B — Official solution is handwritten in scanned booklet; typed worked solution generated from first principles.

**Correct Answer: (D) Quadrant IV**

---

### Worked Solution

**Factor out $2e^{-i5\pi/12}$:**

$$2e^{-i5\pi/12} + 2e^{i\pi/12} = 2e^{-i5\pi/12}\!\left(1 + e^{i\pi/12 - (-i5\pi/12)}\right) = 2e^{-i5\pi/12}\!\left(1 + e^{i\pi/2}\right)$$

Since $e^{i\pi/2} = i$:
$$= 2e^{-i5\pi/12}(1 + i)$$

Now $1 + i = \sqrt{2}\,e^{i\pi/4}$, so:
$$= 2\sqrt{2}\,e^{i(-5\pi/12 + \pi/4)} = 2\sqrt{2}\,e^{i(-5\pi/12 + 3\pi/12)} = 2\sqrt{2}\,e^{-i\pi/6}$$

**Determine the quadrant** from $\arg = -\dfrac{\pi}{6}$:

Since $-\dfrac{\pi}{6}$ lies in $\left(-\dfrac{\pi}{2}, 0\right)$:
- $\operatorname{Re} = 2\sqrt{2}\cos\!\left(-\tfrac{\pi}{6}\right) = 2\sqrt{2}\cdot\dfrac{\sqrt{3}}{2} > 0$
- $\operatorname{Im} = 2\sqrt{2}\sin\!\left(-\tfrac{\pi}{6}\right) = 2\sqrt{2}\cdot\!\left(-\tfrac{1}{2}\right) < 0$

$\Rightarrow$ **Quadrant IV** (positive real, negative imaginary).

**Answer: (D)**

---

*Verified against official Fort Street 2024 solution booklet (solution_page_19.png).*
