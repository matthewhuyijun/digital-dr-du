# Question 13 Solutions & Marking Guidelines

## Part a

### 1. Prove that $\frac{1}{a} + \frac{1}{b} \ge \frac{4}{s}$ given $a > 0$, $b > 0$, $s > 0$ and $a + b = s$. *(2 marks)*

#### Solution
Consider the difference:
$$\frac{1}{a} + \frac{1}{b} - \frac{4}{a+b} = \frac{a+b}{ab} - \frac{4}{a+b} = \frac{(a+b)^2 - 4ab}{ab(a+b)}$$
$$\frac{(a+b)^2 - 4ab}{ab(a+b)} = \frac{a^2 + 2ab + b^2 - 4ab}{ab(a+b)} = \frac{a^2 - 2ab + b^2}{ab(a+b)} = \frac{(a-b)^2}{ab(a+b)}$$
Since $a > 0$ and $b > 0$:
*   $ab > 0$ and $a+b > 0 \implies ab(a+b) > 0$.
*   $(a-b)^2 \ge 0$ for all real $a, b$.

Thus:
$$\frac{(a-b)^2}{ab(a+b)} \ge 0 \implies \frac{1}{a} + \frac{1}{b} \ge \frac{4}{a+b}$$
Substitute $a+b = s$:
$$\frac{1}{a} + \frac{1}{b} \ge \frac{4}{s} \quad \text{[Q.E.D.]}$$

---

### 2. Prove that $\frac{1}{a^2} + \frac{1}{b^2} \ge \frac{8}{s^2}$. *(2 marks)*

#### Solution
Recall the basic identity $x^2 + y^2 \ge \frac{1}{2}(x+y)^2$, which comes from:
$$(x-y)^2 \ge 0 \implies x^2 - 2xy + y^2 \ge 0 \implies 2x^2 + 2y^2 \ge x^2 + 2xy + y^2 = (x+y)^2 \implies x^2 + y^2 \ge \frac{1}{2}(x+y)^2$$
Let $x = \frac{1}{a}$ and $y = \frac{1}{b}$:
$$\frac{1}{a^2} + \frac{1}{b^2} \ge \frac{1}{2}\left(\frac{1}{a} + \frac{1}{b}\right)^2$$
Using our result from part (1), we know $\frac{1}{a} + \frac{1}{b} \ge \frac{4}{s}$:
$$\left(\frac{1}{a} + \frac{1}{b}\right)^2 \ge \left(\frac{4}{s}\right)^2 = \frac{16}{s^2}$$
Substitute this back:
$$\frac{1}{a^2} + \frac{1}{b^2} \ge \frac{1}{2} \left(\frac{16}{s^2}\right) = \frac{8}{s^2} \quad \text{[Q.E.D.]}$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part a)
*   **Part a(1) — [2 Marks Total]**:
    *   **2 Marks**: Complete and logically sound algebraic proof (either via difference method, AM-HM inequality, or expansion of $(a+b)(1/a + 1/b) \ge 4$).
    *   **1 Mark**: Sets up the algebraic inequality or starts the difference calculation but makes a minor sign error or lacks final justification of why $(a-b)^2 \ge 0$.
*   **Part a(2) — [2 Marks Total]**:
    *   **2 Marks**: Correctly links the result of part (1) using the identity $x^2 + y^2 \ge \frac{1}{2}(x+y)^2$ or another valid method to show $\frac{1}{a^2} + \frac{1}{b^2} \ge \frac{8}{s^2}$.
    *   **1 Mark**: Understands that they must square both sides of the part (1) inequality but fails to handle the cross-term correctly, or makes an algebraic slip.

---

## Part b

### 1. Find $Q(a,b,c)$ given $P(3,2,1)$ lies on sphere $\mathcal{S}_1$ with centre $C(2,3,4)$ and $PQ$ is a diameter. *(1 mark)*

#### Solution
Since $PQ$ is a diameter, $C$ is the midpoint of $PQ$:
$$\vec{OC} = \frac{\vec{OP} + \vec{OQ}}{2} \implies \vec{OQ} = 2\vec{OC} - \vec{OP}$$
Substitute the coordinates:
$$\begin{pmatrix}a\\b\\c\end{pmatrix} = 2\begin{pmatrix}2\\3\\4\end{pmatrix} - \begin{pmatrix}3\\2\\1\end{pmatrix} = \begin{pmatrix}4\\6\\8\end{pmatrix} - \begin{pmatrix}3\\2\\1\end{pmatrix} = \begin{pmatrix}1\\4\\7\end{pmatrix}$$
Thus, $Q$ is the point $(1, 4, 7)$.

---

### 2. Show that the line with vector equation $\vec{r} = \begin{pmatrix}3\\2\\1\end{pmatrix} + \lambda \begin{pmatrix}4\\1\\1\end{pmatrix}$ is a tangent to the sphere $\mathcal{S}_1$. *(2 marks)*

#### Solution
*   The line passes through $P(3,2,1)$ since substituting $\lambda = 0$ gives the point $P$.
*   For the line to be a tangent to the sphere at $P$, the direction of the line $\vec{d} = \begin{pmatrix}4\\1\\1\end{pmatrix}$ must be perpendicular to the radial vector $\vec{PC}$ (which connects the point of contact to the center of the sphere).
*   Find the radial vector $\vec{PC}$:
    $$\vec{PC} = \vec{OC} - \vec{OP} = \begin{pmatrix}2\\3\\4\end{pmatrix} - \begin{pmatrix}3\\2\\1\end{pmatrix} = \begin{pmatrix}-1\\1\\3\end{pmatrix}$$
*   Calculate the dot product of $\vec{d}$ and $\vec{PC}$:
    $$\vec{d} \cdot \vec{PC} = \begin{pmatrix}4\\1\\1\end{pmatrix} \cdot \begin{pmatrix}-1\\1\\3\end{pmatrix} = 4(-1) + 1(1) + 1(3) = -4 + 1 + 3 = 0$$
Since their dot product is 0, the direction of the line is perpendicular to the radius at the point $P$ on the sphere. Thus, the line $\vec{r}$ is a tangent to the sphere at $P$.

---

### 3. Find the vector equation of the line $l$ through $Q$ which is perpendicular to both $PQ$ and the direction of $\vec{r}$. *(3 marks)*

#### Solution
*   The line $l$ passes through $Q(1,4,7)$.
*   The direction of $l$ (let it be $\vec{u} = \begin{pmatrix}x\\y\\z\end{pmatrix}$) must be perpendicular to:
    1.  The direction of $PQ$, which is the radial vector $\vec{CQ} = \vec{OQ} - \vec{OC} = \begin{pmatrix}1\\4\\7\end{pmatrix} - \begin{pmatrix}2\\3\\4\end{pmatrix} = \begin{pmatrix}-1\\1\\3\end{pmatrix}$ (or simply $\vec{PC} = \begin{pmatrix}-1\\1\\3\end{pmatrix}$).
    2.  The direction of the tangent line $\vec{d} = \begin{pmatrix}4\\1\\1\end{pmatrix}$.
*   To find a direction vector $\vec{u}$ perpendicular to both $\vec{PC}$ and $\vec{d}$, compute their **cross product**:
    $$\vec{u} = \vec{PC} \times \vec{d} = \det \begin{pmatrix} \vec{i} & \vec{j} & \vec{k} \\ -1 & 1 & 3 \\ 4 & 1 & 1 \end{pmatrix}$$
    $$\vec{u} = \vec{i}(1 \times 1 - 3 \times 1) - \vec{j}((-1) \times 1 - 3 \times 4) + \vec{k}((-1) \times 1 - 1 \times 4)$$
    $$\vec{u} = \vec{i}(1 - 3) - \vec{j}(-1 - 12) + \vec{k}(-1 - 4)$$
    $$\vec{u} = -2\vec{i} + 13\vec{j} - 5\vec{k} = \begin{pmatrix}-2\\13\\-5\end{pmatrix} \quad \left(\text{or } \begin{pmatrix}2\\-13\\5\end{pmatrix}\right)$$
*   Therefore, the vector equation of the line $l$ is:
    $$\vec{l} = \begin{pmatrix}1\\4\\7\end{pmatrix} + \mu \begin{pmatrix}2\\-13\\5\end{pmatrix} \quad \text{for } \mu \in \mathbb{R}$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part b)
*   **Part b(1) — [1 Mark Total]**:
    *   **1 Mark**: Correctly finds the coordinates $Q(1,4,7)$ using the midpoint formula.
*   **Part b(2) — [2 Marks Total]**:
    *   **2 Marks**: Correctly calculates vector $\vec{PC}$, states that a tangent line is perpendicular to the radius at the boundary, and calculates the dot product to be 0.
    *   **1 Mark**: Calculates $\vec{PC}$ and attempts dot product but makes a calculation slip.
*   **Part b(3) — [3 Marks Total]**:
    *   **3 Marks**: Correctly calculates the direction vector using the cross product of $\vec{PC}$ and $\vec{d}$ (resulting in $\pm\begin{pmatrix}2\\-13\\5\end{pmatrix}$), and writes the complete vector equation using the correct point $Q$.
    *   **2 Marks**: Performs the cross product but makes a minor calculation error in one component, but compiles the line equation correctly.
    *   **1 Mark**: Identifies that cross product is needed but makes multiple errors in calculation.

---

## Part c

### 1. Prove that $\vec{AX} = \mu \left( \vec{q} + \frac{3}{4}\vec{p} \right)$. *(2 marks)*

#### Solution
From the geometry of the parallelogram:
*   $\vec{AD} = \vec{q} \implies \vec{BC} = \vec{q}$
*   $\vec{AB} = \vec{p} \implies \vec{DC} = \vec{p}$
*   $E$ lies on $DC$ such that $DE = \frac{3}{4} DC \implies \vec{DE} = \frac{3}{4}\vec{p}$.
*   Express the vector $\vec{AE}$:
    $$\vec{AE} = \vec{AD} + \vec{DE} = \vec{q} + \frac{3}{4}\vec{p}$$
*   Since $X$ lies on $AE$ such that $\vec{AX} = \mu \vec{AE}$:
    $$\vec{AX} = \mu \left( \vec{q} + \frac{3}{4}\vec{p} \right) \quad \text{[Q.E.D.]}$$

---

### 2. Hence, or otherwise, prove that $AE$ bisects $DF$. *(3 marks)*

#### Solution
We are required to show that $X$ is the midpoint of $DF$, which means $\lambda = \frac{1}{2}$ (so $\vec{DX} = \frac{1}{2}\vec{DF}$).

1.  **Express $\vec{DF}$ in terms of $\vec{p}$ and $\vec{q}$**:
    Since $BF = \frac{1}{3} BC$ and $\vec{BC} = \vec{q} \implies \vec{BF} = \frac{1}{3}\vec{q}$.
    $$\vec{DF} = \vec{DA} + \vec{AB} + \vec{BF} = -\vec{q} + \vec{p} + \frac{1}{3}\vec{q} = \vec{p} - \frac{2}{3}\vec{q}$$

2.  **Express $\vec{DX}$ using $\lambda$**:
    $$\vec{DX} = \lambda \vec{DF} = \lambda \left( \vec{p} - \frac{2}{3}\vec{q} \right) = \lambda \vec{p} - \frac{2}{3}\lambda \vec{q}$$

3.  **Express the vector loop $\vec{AX}$**:
    $$\vec{AX} = \vec{AD} + \vec{DX} = \vec{q} + \left( \lambda \vec{p} - \frac{2}{3}\lambda \vec{q} \right) = \lambda \vec{p} + \left(1 - \frac{2}{3}\lambda\right)\vec{q}$$

4.  **Equate the two expressions for $\vec{AX}$**:
    From part (1), $\vec{AX} = \frac{3}{4}\mu \vec{p} + \mu \vec{q}$.
    $$\frac{3}{4}\mu \vec{p} + \mu \vec{q} = \lambda \vec{p} + \left(1 - \frac{2}{3}\lambda\right)\vec{q}$$
    Since vectors $\vec{p}$ and $\vec{q}$ are not parallel (independent), we can equate their coefficients:
    *   **$\vec{p}$ coefficient**:
        $$\lambda = \frac{3}{4}\mu \implies \mu = \frac{4}{3}\lambda$$
    *   **$\vec{q}$ coefficient**:
        $$\mu = 1 - \frac{2}{3}\lambda$$
    *   **Solve for $\lambda$**:
        $$\frac{4}{3}\lambda = 1 - \frac{2}{3}\lambda \implies \frac{4}{3}\lambda + \frac{2}{3}\lambda = 1 \implies \frac{6}{3}\lambda = 1 \implies 2\lambda = 1 \implies \lambda = \frac{1}{2}$$
    *   **Find $\mu$**:
        $$\mu = \frac{4}{3}\left(\frac{1}{2}\right) = \frac{2}{3}$$

Since $\lambda = \frac{1}{2}$, the point $X$ is the midpoint of $DF$. This proves that the line segment $AE$ bisects $DF$.

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part c)
*   **Part c(1) — [2 Marks Total]**:
    *   **2 Marks**: Correctly identifies $\vec{DE} = \frac{3}{4}\vec{p}$ and successfully writes the vector addition $\vec{AE} = \vec{q} + \frac{3}{4}\vec{p}$ to prove the result.
    *   **1 Mark**: Attempts vector addition but makes a mistake in the ratio or coordinates of $E$.
*   **Part c(2) — [3 Marks Total]**:
    *   **3 Marks**: Correctly expresses $\vec{DF}$, sets up the vector loop equation for $\vec{AX}$, equates components to solve the simultaneous linear system, and obtains $\lambda = \frac{1}{2}$ to conclude $AE$ bisects $DF$.
    *   **2 Marks**: Equates coefficients correctly but makes an arithmetic error when solving the simultaneous equations.
    *   **1 Mark**: Correctly expresses $\vec{DF}$ but fails to set up the simultaneous system or vector loop.
