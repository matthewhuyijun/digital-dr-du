Let $S(n)$ be the statement that $2^{n+2} + 3^{2n+1} = 7M$ for some integer $M$.

**Step 1: Show $S(1)$ is true**
For $n = 1$:

$$2^{1+2} + 3^{2(1)+1} = 2^3 + 3^3 = 8 + 27 = 35$$

Since $35 = 7 \times 5$, which is divisible by 7, $S(1)$ is true.

**Step 2: Assume $S(k)$ is true**
Assume that for a positive integer $k$, $S(k)$ is true, i.e.:

$$2^{k+2} + 3^{2k+1} = 7M \quad \text{for some integer } M$$

This implies $2^{k+2} = 7M - 3^{2k+1}$.

**Step 3: Prove $S(k+1)$ is true**
We want to show that $2^{(k+1)+2} + 3^{2(k+1)+1}$ is divisible by 7, i.e.:

$$2^{k+3} + 3^{2k+3} = 7N \quad \text{for some integer } N$$

Starting with the LHS:

$$\text{LHS} = 2^{k+3} + 3^{2k+3}$$
$$\quad = 2 \cdot 2^{k+2} + 3^2 \cdot 3^{2k+1}$$
$$\quad = 2 \cdot 2^{k+2} + 9 \cdot 3^{2k+1}$$

Substitute the inductive hypothesis $2^{k+2} = 7M - 3^{2k+1}$:

$$\quad = 2 \left( 7M - 3^{2k+1} \right) + 9 \cdot 3^{2k+1}$$
$$\quad = 14M - 2 \cdot 3^{2k+1} + 9 \cdot 3^{2k+1}$$
$$\quad = 14M + 7 \cdot 3^{2k+1}$$
$$\quad = 7 \left( 2M + 3^{2k+1} \right)$$

Since $M$ is an integer and $k \ge 1$ is a positive integer, $N = 2M + 3^{2k+1}$ is also an integer.
Therefore, $\text{LHS} = 7N$, which is divisible by 7.

Thus, $S(k+1)$ is true if $S(k)$ is assumed true.

**Conclusion**:
Since the base case $S(1)$ is true, and the inductive step has been proven, by the principle of mathematical induction, the statement $S(n)$ is true for all positive integers $n \ge 1$.