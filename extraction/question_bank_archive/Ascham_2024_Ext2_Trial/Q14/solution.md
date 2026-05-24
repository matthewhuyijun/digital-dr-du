# Question 14 Solutions & Marking Guidelines

## Part a

### 1. Find the minimum value of $f(x) = x - n\ln x$ for $x > 0$, $n = 1, 2, 3, 4, \dots$ *(2 marks)*

#### Solution
*   **Find Stationary Points**:
    Differentiate $f(x)$ with respect to $x$:
    $$f'(x) = \frac{d}{dx}(x - n\ln x) = 1 - \frac{n}{x}$$
    Set $f'(x) = 0$:
    $$1 - \frac{n}{x} = 0 \implies \frac{n}{x} = 1 \implies x = n$$
*   **Determine Nature**:
    Find the second derivative $f''(x)$:
    $$f''(x) = \frac{d}{dx}\left(1 - n x^{-1}\right) = n x^{-2} = \frac{n}{x^2}$$
    At $x = n$:
    $$f''(n) = \frac{n}{n^2} = \frac{1}{n}$$
    Since $n \ge 1 > 0$, $f''(n) > 0$, which confirms a **local and global minimum** at $x = n$.
*   **Calculate Minimum Value**:
    $$f(n) = n - n\ln n$$
    Thus, the minimum value is $n - n\ln n$ at $x = n$.

---

### 2. Hence prove that $\frac{e^x}{x^n} > \frac{e^n}{n^n}$ for all $x > n$. *(2 marks)*

#### Solution
*   Since $f(x)$ has its unique global minimum at $x = n$, for any $x > n$:
    $$f(x) > f(n)$$
    Substitute the functions:
    $$x - n\ln x > n - n\ln n$$
    Rearrange terms to group logarithms and linear variables:
    $$n\ln n - n\ln x > n - x$$
    $$n(\ln n - \ln x) > n - x$$
    $$n \ln\left(\frac{n}{x}\right) > n - x$$
    Multiply by $-1$ (which reverses the inequality):
    $$-n \ln\left(\frac{n}{x}\right) < x - n \implies n \ln\left(\frac{x}{n}\right) < x - n \quad \text{... wait! Let's do it simpler:}$$
    Let's rearrange $x - n\ln x > n - n\ln n$:
    $$x - n > n\ln x - n\ln n = n\ln\left(\frac{x}{n}\right) = \ln\left(\frac{x^n}{n^n}\right)$$
    Take exponentials on both sides (since $e^y$ is a strictly increasing function):
    $$e^{x-n} > \frac{x^n}{n^n}$$
    $$\frac{e^x}{e^n} > \frac{x^n}{n^n}$$
    Multiply by $e^n$ and divide by $x^n$ (both are positive for $x > 0, n \ge 1$):
    $$\frac{e^x}{x^n} > \frac{e^n}{n^n} \quad \text{[Q.E.D.]}$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part a)
*   **Part a(1) — [2 Marks Total]**:
    *   **2 Marks**: Correctly differentiates, solves for $x = n$, verifies the nature of the turning point (using second derivative or first derivative table), and states the minimum value $n - n\ln n$.
    *   **1 Mark**: Finds $x = n$ and $f(n) = n - n\ln n$, but fails to verify the nature (minimum).
*   **Part a(2) — [2 Marks Total]**:
    *   **2 Marks**: Starts from $f(x) > f(n)$ for $x > n$, applies logarithm laws and exponentials correctly, and algebraic simplifies to the required inequality.
    *   **1 Mark**: Sets up $x - n\ln x > n - n\ln n$ but gets stuck or makes an algebraic slip while manipulating logs and exponentials.

---

## Part b

### 1. Show that $I_n = \frac{1}{n}[\cos^{n-1}x \sin x]_0^{\pi/2} + \frac{n-1}{n}I_{n-2}$. *(3 marks)*

#### Solution
We are integrating $I_n = \int_0^{\pi/2} \cos^n x \, dx$.
Split the integrand:
$$I_n = \int_0^{\pi/2} \cos^{n-1}x \cdot \cos x \, dx$$
Apply **Integration by Parts** ($\int u \, dv = uv - \int v \, du$):
Let:
*   $u = \cos^{n-1}x \implies du = (n-1)\cos^{n-2}x(-\sin x) \, dx$
*   $dv = \cos x \, dx \implies v = \sin x$

Substitute into the integration by parts formula:
$$I_n = \Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} - \int_0^{\pi/2} \sin x \Big( -(n-1)\cos^{n-2}x \sin x \Big) \, dx$$
$$I_n = \Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} + (n-1)\int_0^{\pi/2} \cos^{n-2}x \sin^2 x \, dx$$
Use the identity $\sin^2 x = 1 - \cos^2 x$:
$$I_n = \Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} + (n-1)\int_0^{\pi/2} \cos^{n-2}x (1 - \cos^2 x) \, dx$$
$$I_n = \Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} + (n-1)\int_0^{\pi/2} \cos^{n-2}x \, dx - (n-1)\int_0^{\pi/2} \cos^n x \, dx$$
Identify the integrals as $I_{n-2}$ and $I_n$:
$$I_n = \Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} + (n-1)I_{n-2} - (n-1)I_n$$
Move $(n-1)I_n$ to the LHS:
$$I_n + (n-1)I_n = \Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} + (n-1)I_{n-2}$$
$$n I_n = \Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} + (n-1)I_{n-2}$$
Divide by $n$:
$$I_n = \frac{1}{n}\Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} + \frac{n-1}{n}I_{n-2} \quad \text{[Q.E.D.]}$$

---

### 2. Use the identity above to find $\int_0^{\pi/2} \cos^5 x \, dx$. *(2 marks)*

#### Solution
*   **Evaluate the boundary term**:
    For any $n > 1$:
    $$\Big[ \cos^{n-1}x \sin x \Big]_0^{\pi/2} = \cos^{n-1}\left(\frac{\pi}{2}\right)\sin\left(\frac{\pi}{2}\right) - \cos^{n-1}(0)\sin(0) = 0 \cdot 1 - 1 \cdot 0 = 0$$
    Thus, for $n > 1$, the reduction formula simplifies to:
    $$I_n = \frac{n-1}{n} I_{n-2}$$
*   **Compute $I_5$**:
    For $n = 5$:
    $$I_5 = \frac{4}{5} I_3$$
    For $n = 3$:
    $$I_3 = \frac{2}{3} I_1$$
    For $n = 1$:
    $$I_1 = \int_0^{\pi/2} \cos x \, dx = \Big[ \sin x \Big]_0^{\pi/2} = \sin\left(\frac{\pi}{2}\right) - \sin(0) = 1 - 0 = 1$$
*   **Combine**:
    $$I_5 = \frac{4}{5} \times \frac{2}{3} \times 1 = \frac{8}{15}$$
    Thus, $\int_0^{\pi/2} \cos^5 x \, dx = \frac{8}{15}$.

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part b)
*   **Part b(1) — [3 Marks Total]**:
    *   **3 Marks**: Correctly splits the integrand, executes integration by parts, uses $\sin^2 x = 1 - \cos^2 x$, collects $I_n$ terms, and obtains the formula.
    *   **2 Marks**: Performs integration by parts and uses trig identity, but makes a sign error or algebraic slip when collecting terms.
    *   **1 Mark**: Correctly sets up the integration by parts parts ($u$ and $dv$) but fails to complete the integration.
*   **Part b(2) — [2 Marks Total]**:
    *   **2 Marks**: Correctly evaluates the boundary term to 0, applies the reduction formula recursively to express $I_5 = \frac{4}{5} \times \frac{2}{3} I_1$, evaluates $I_1 = 1$, and gets $\frac{8}{15}$.
    *   **1 Mark**: Applies the reduction formula but makes an arithmetic error, or fails to integrate $I_1$ correctly.

---

## Part c

### 1. Use mathematical induction to prove that $n! > 2^n$ for $n > 3$. *(3 marks)*

#### Solution
Let $P(n)$ be the proposition that $n! > 2^n$ for $n \ge 4$, $n \in \mathbb{Z}$.

*   **Base Case: Prove $P(4)$ is true**:
    $$\text{LHS} = 4! = 24$$
    $$\text{RHS} = 2^4 = 16$$
    Since $24 > 16$, the base case $P(4)$ is true.
*   **Inductive Step**:
    Assume $P(k)$ is true for some integer $k \ge 4$, i.e.:
    $$k! > 2^k \quad \text{(Inductive Hypothesis)}$$
    We must prove $P(k+1)$ is true, i.e.:
    $$(k+1)! > 2^{k+1}$$
    *   **Proof**:
        $$(k+1)! = (k+1) \cdot k!$$
        Apply the inductive hypothesis ($k! > 2^k$):
        $$(k+1)! > (k+1) \cdot 2^k$$
        Since $k \ge 4$, it follows that $k+1 \ge 5 > 2$. Therefore:
        $$(k+1)! > 2 \cdot 2^k = 2^{k+1}$$
        Thus, $P(k+1)$ is true.
*   **Conclusion**:
    By the principle of mathematical induction, $n! > 2^n$ is true for all integers $n > 3$.

---

### 2. Hence prove that $\sum_{k=4}^n \frac{1}{k!} < \sum_{k=4}^n \frac{1}{2^k}$. *(2 marks)*

#### Solution
From part (1), we have proved that for any integer $k \ge 4$:
$$k! > 2^k > 0$$
Since both terms are positive, taking their reciprocals reverses the inequality:
$$\frac{1}{k!} < \frac{1}{2^k} \quad \text{for all } k \ge 4$$
Summing both sides from $k = 4$ to $n$:
$$\sum_{k=4}^n \frac{1}{k!} < \sum_{k=4}^n \frac{1}{2^k} \quad \text{[Q.E.D.]}$$

---

### 3. Explain why $\lim_{n\to\infty} \left( \frac{1}{4!} + \frac{1}{5!} + \frac{1}{6!} + \frac{1}{7!} + \dots + \frac{1}{n!} \right) < \frac{1}{8}$. *(1 mark)*

#### Solution
Take the limit as $n \to \infty$ on both sides of the inequality from part (2):
$$\lim_{n\to\infty} \sum_{k=4}^n \frac{1}{k!} < \lim_{n\to\infty} \sum_{k=4}^n \frac{1}{2^k} = \sum_{k=4}^\infty \frac{1}{2^k}$$
The RHS is an infinite **geometric series** with first term $a = \frac{1}{2^4} = \frac{1}{16}$ and common ratio $r = \frac{1}{2}$.
Since $|r| < 1$, the series converges to:
$$S_\infty = \frac{a}{1 - r} = \frac{1/16}{1 - 1/2} = \frac{1/16}{1/2} = \frac{2}{16} = \frac{1}{8}$$
Therefore:
$$\lim_{n\to\infty} \sum_{k=4}^n \frac{1}{k!} < \frac{1}{8} \quad \text{[Q.E.D.]}$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part c)
*   **Part c(1) — [3 Marks Total]**:
    *   **3 Marks**: Correctly establishes the base case $P(4)$, states the inductive hypothesis, performs the algebraic step multiplying by $(k+1)$, uses the inequality $k+1 > 2$, and writes a formal conclusion.
    *   **2 Marks**: Correctly runs the induction but fails to justify why $k+1 > 2$, or misses the base case calculation.
    *   **1 Mark**: Establishes the base case but fails to perform the inductive step.
*   **Part c(2) — [2 Marks Total]**:
    *   **2 Marks**: Correctly takes reciprocals to reverse the inequality $\frac{1}{k!} < \frac{1}{2^k}$ and sums both sides from $k=4$ to $n$.
    *   **1 Mark**: Takes reciprocals but makes a notation error or doesn't mention the boundary $k \ge 4$.
*   **Part c(3) — [1 Mark Total]**:
    *   **1 Mark**: Correctly identifies the infinite geometric series on the RHS, calculates its sum to be $\frac{1}{8}$, and states that the limit is bounded by this sum.
