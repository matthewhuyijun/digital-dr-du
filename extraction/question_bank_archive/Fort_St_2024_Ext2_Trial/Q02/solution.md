## Fort Street 2024 Ext2 — Q02 Solution

**Source scenario:** Scenario B — Official solution is handwritten in scanned booklet; typed worked solution generated from first principles.

**Correct Answer: (C) $\dfrac{3}{4}\sqrt[3]{x^4 - 4x} + C$**

---

### Worked Solution

**Identify the substitution.** Notice that the derivative of $x^4 - 4x$ is:
$$\frac{d}{dx}(x^4 - 4x) = 4x^3 - 4 = 4(x^3 - 1)$$

So let $u = x^4 - 4x$, giving $du = 4(x^3-1)\,dx$, i.e., $(x^3-1)\,dx = \dfrac{du}{4}$.

**Substitute:**
$$\int \frac{x^3 - 1}{(x^4-4x)^{2/3}}\,dx = \int \frac{1}{u^{2/3}} \cdot \frac{du}{4} = \frac{1}{4}\int u^{-2/3}\,du$$

**Integrate:**
$$= \frac{1}{4} \cdot \frac{u^{1/3}}{1/3} + C = \frac{3}{4}\,u^{1/3} + C = \frac{3}{4}\sqrt[3]{x^4 - 4x} + C$$

**Answer: (C)**

---

*Verified against official Fort Street 2024 solution booklet (solution_page_18.png).*
