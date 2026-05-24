## Fort Street 2024 Ext2 — Q05 Solution

**Source scenario:** Scenario B — Official solution is handwritten in scanned booklet; typed worked solution generated from first principles.

**Correct Answer: (B) 3**

---

### Worked Solution

**Expand $(n+i)^4$ using the Binomial Theorem:**
$$(n+i)^4 = n^4 + \binom{4}{1}n^3 i + \binom{4}{2}n^2 i^2 + \binom{4}{3}n\,i^3 + i^4$$
$$= n^4 + 4n^3 i - 6n^2 - 4ni + 1$$
$$= (n^4 - 6n^2 + 1) + (4n^3 - 4n)i$$

**Form the full expression:**
$$n^4 + (n+i)^4 = n^4 + (n^4 - 6n^2 + 1) + (4n^3 - 4n)i$$
$$= \underbrace{(2n^4 - 6n^2 + 1)}_{\text{real part}} + \underbrace{(4n^3 - 4n)}_{\text{imaginary part}}i$$

**Condition for this to be a real integer:** the imaginary part must equal zero:
$$4n^3 - 4n = 0 \implies 4n(n^2 - 1) = 0 \implies 4n(n-1)(n+1) = 0$$

$$\therefore n = 0,\quad n = 1,\quad n = -1$$

These give real part values $1$, $-3$, and $-3$ respectively — all integers. ✓

There are **3** integer values of $n$.

**Answer: (B)**

---

*Verified against official Fort Street 2024 solution booklet (solution_page_19.png).*
