## Fort Street 2024 Ext2 — Q03 Solution

**Source scenario:** Scenario B — Official solution is handwritten in scanned booklet; typed worked solution generated from first principles.

**Correct Answer: (D) 1**

---

### Worked Solution

Use **integration by parts**: let $u = x$ and $dv = \sin x\,dx$.

Then $du = dx$ and $v = -\cos x$.

$$\int_0^{\pi/2} x\sin x\,dx = \Big[-x\cos x\Big]_0^{\pi/2} + \int_0^{\pi/2}\cos x\,dx$$

**Evaluate the boundary term:**
$$\Big[-x\cos x\Big]_0^{\pi/2} = -\frac{\pi}{2}\cos\!\frac{\pi}{2} + 0\cdot\cos 0 = -\frac{\pi}{2}(0) + 0 = 0$$

**Evaluate the remaining integral:**
$$\int_0^{\pi/2}\cos x\,dx = \Big[\sin x\Big]_0^{\pi/2} = \sin\frac{\pi}{2} - \sin 0 = 1 - 0 = 1$$

**Combine:**
$$\int_0^{\pi/2} x\sin x\,dx = 0 + 1 = \boxed{1}$$

**Answer: (D)**

---

*Verified against official Fort Street 2024 solution booklet (solution_page_18.png).*
