## Fort Street 2024 Ext2 — Q08 Solution

**Source scenario:** Scenario B — Official solution is handwritten in scanned booklet; typed worked solution generated from first principles.

**Correct Answer: (A) Point $A$**

---

### Worked Solution

Set up the trajectory. Launch from the origin with speed $V$ at angle $\theta$:
$$\mathbf{v}(t) = \begin{pmatrix} V\cos\theta \\ V\sin\theta - 9.8t \end{pmatrix}, \quad \mathbf{r}(t) = \begin{pmatrix} V\cos\theta\cdot t \\ V\sin\theta\cdot t - 4.9t^2 \end{pmatrix}, \quad \mathbf{a}(t) = \begin{pmatrix} 0 \\ -9.8 \end{pmatrix}$$

**Condition 1: $\mathbf{v}(t) \cdot \mathbf{a}(t) < 0$**

$$\mathbf{v} \cdot \mathbf{a} = (V\cos\theta)(0) + (V\sin\theta - 9.8t)(-9.8) = -9.8(V\sin\theta - 9.8t)$$

This is negative $\iff V\sin\theta - 9.8t > 0 \iff$ the particle is still **ascending** (before reaching apex $B$).

So Condition 1 holds for $t \in (0, t_B)$ where $t_B = \dfrac{V\sin\theta}{9.8}$.

**Condition 2: $\mathbf{r}(t) \cdot \mathbf{v}(t) > 0$**

$$\mathbf{r} \cdot \mathbf{v} = V\cos\theta \cdot (V\cos\theta \cdot t) + (V\sin\theta - 9.8t)(V\sin\theta \cdot t - 4.9t^2)$$
$$= V^2\cos^2\!\theta\cdot t + t(V\sin\theta - 9.8t)\!\left(V\sin\theta - 4.9t\right)$$

For small $t > 0$ (just after launch), both terms are positive since $(V\sin\theta - 9.8t) > 0$ and $(V\sin\theta - 4.9t) > 0$. So Condition 2 holds early in the ascending phase.

**Eliminating other points:**

- **Point $B$ (apex):** $V\sin\theta - 9.8t_B = 0$, so $\mathbf{v}\cdot\mathbf{a} = 0$. Condition 1 fails (equality, not strict).
- **Points $C$, $D$ (descending):** $t > t_B$, so $V\sin\theta - 9.8t < 0$, giving $\mathbf{v}\cdot\mathbf{a} > 0$. Condition 1 fails.

Only **point $A$** (which lies on the ascending arc between launch and apex) satisfies both conditions for all valid $V > 0$, $0 < \theta < 90°$.

**Answer: (A)**

---

*Verified against official Fort Street 2024 solution booklet (solution_page_20.png).*
