## Fort Street 2024 Ext2 — Q09 Solution

**Source scenario:** Scenario B — Official solution is handwritten in scanned booklet; typed worked solution generated from first principles.

**Correct Answer: (B) The velocity decreases until it eventually comes to rest.**

---

### Worked Solution

Let $k > 0$ be the constant of proportionality. The resistive force is $kv^2$ (opposing motion).
The driving force is $\dfrac{1}{2}kv^2$ (in the direction of motion).

**Net force (Newton's second law):**
$$m\ddot{x} = \frac{1}{2}kv^2 - kv^2 = -\frac{1}{2}kv^2$$

So:
$$ma = -\frac{k}{2}v^2 \implies a = -\frac{k}{2m}v^2$$

Since $a < 0$ for all $v \neq 0$, the **velocity is always decreasing**.

**Long-term behaviour** — separate variables using $a = v\,\dfrac{dv}{dx}$:

$$v\,\frac{dv}{dx} = -\frac{k}{2m}v^2 \implies \frac{dv}{dx} = -\frac{k}{2m}v$$

$$\int \frac{dv}{v} = -\frac{k}{2m}\int dx \implies \ln v = -\frac{k}{2m}x + C$$

With $v = 5$ at $x = 0$: $v = 5e^{-kx/(2m)}$

As $x \to \infty$, $v \to 0$. The vehicle **never reaches a fixed terminal velocity** — it decelerates towards rest asymptotically.

**Answer: (B)**

---

*Verified against official Fort Street 2024 solution booklet (solution_page_21.png).*
