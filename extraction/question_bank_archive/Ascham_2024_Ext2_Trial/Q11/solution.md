# Question 11 Solutions & Marking Guidelines

## Part a

### 1. Find $\arg z$ and $|z|$ given $z = -1 + i\sqrt{3}$. *(2 marks)*

#### Solution
For $z = x + iy = -1 + i\sqrt{3}$:
*   **Modulus $|z|$**:
    $$|z| = \sqrt{x^2 + y^2} = \sqrt{(-1)^2 + (\sqrt{3})^2} = \sqrt{1 + 3} = \sqrt{4} = 2$$
*   **Argument $\arg z$**:
    The complex number $z = -1 + i\sqrt{3}$ lies in the **second quadrant** (since $x < 0$ and $y > 0$).
    $$\theta = \pi - \tan^{-1}\left(\frac{|y|}{|x|}\right) = \pi - \tan^{-1}\left(\frac{\sqrt{3}}{1}\right) = \pi - \frac{\pi}{3} = \frac{2\pi}{3}$$
    Thus:
    $$|z| = 2 \quad \text{and} \quad \arg z = \frac{2\pi}{3}$$

---

### 2. Find $z^{15}$ in Cartesian form. *(2 marks)*

#### Solution
Express $z$ in polar (modulus-argument) form:
$$z = 2 \left( \cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3} \right)$$
Apply **De Moivre's Theorem**:
$$z^{15} = 2^{15} \left( \cos\frac{2\pi \times 15}{3} + i\sin\frac{2\pi \times 15}{3} \right)$$
$$z^{15} = 2^{15} \big( \cos(10\pi) + i\sin(10\pi) \big)$$
Since $\cos(10\pi) = 1$ and $\sin(10\pi) = 0$:
$$z^{15} = 32768 (1 + 0i) = 32768 + 0i \quad (\text{or } 2^{15} + 0i)$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part a)
*   **Part a(1) — [2 Marks Total]**:
    *   **2 Marks**: Correctly identifies $|z| = 2$ and $\arg z = \frac{2\pi}{3}$ with clear mathematical steps.
    *   **1 Mark**: Correctly finds *either* $|z| = 2$ *or* $\arg z = \frac{2\pi}{3}$ but makes an error in the other (e.g. incorrect quadrant angle like $-\frac{\pi}{3}$ or $\frac{\pi}{3}$).
    *   **0 Marks**: Incorrect modulus and incorrect argument.
*   **Part a(2) — [2 Marks Total]**:
    *   **2 Marks**: Correctly applies De Moivre's Theorem to find $z^{15} = 2^{15} + 0i$ (or $32768 + 0i$) in Cartesian form.
    *   **1 Mark**: Correctly applies De Moivre's Theorem to get the polar form $2^{15}\operatorname{cis}(10\pi)$ but fails to simplify to Cartesian form, or makes a basic arithmetic slip.

---

## Part b
Find $\int_{-3}^3 (x+4)\sqrt{9-x^2} \, dx$. *(4 marks)*

### Solution
Split the integral into two separate integrals:
$$\int_{-3}^3 (x+4)\sqrt{9-x^2} \, dx = \int_{-3}^3 x\sqrt{9-x^2} \, dx + 4\int_{-3}^3 \sqrt{9-x^2} \, dx$$

1.  **Evaluate the first integral $\int_{-3}^3 x\sqrt{9-x^2} \, dx$**:
    Let $f(x) = x\sqrt{9-x^2}$.
    $$f(-x) = (-x)\sqrt{9-(-x)^2} = -x\sqrt{9-x^2} = -f(x)$$
    Since $f(x)$ is an **odd function** and the integration limits are symmetric $[-3, 3]$:
    $$\int_{-3}^3 x\sqrt{9-x^2} \, dx = 0$$

2.  **Evaluate the second integral $4\int_{-3}^3 \sqrt{9-x^2} \, dx$**:
    Geometrically, $y = \sqrt{9-x^2}$ represents the upper half of a circle centered at the origin with radius $r = 3$.
    The integral $\int_{-3}^3 \sqrt{9-x^2} \, dx$ represents the area of this **semicircle**:
    $$\text{Area} = \frac{1}{2} \pi r^2 = \frac{1}{2} \pi (3)^2 = \frac{9\pi}{2}$$
    Therefore:
    $$4\int_{-3}^3 \sqrt{9-x^2} \, dx = 4 \times \frac{9\pi}{2} = 18\pi$$

Combining the two parts:
$$\int_{-3}^3 (x+4)\sqrt{9-x^2} \, dx = 0 + 18\pi = 18\pi$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part b)
*   **[4 Marks Total]**:
    *   **4 Marks**: Splitting the integral, recognizing and justifying that the first part is odd (hence equal to 0), and evaluating the second part geometrically (semicircle area) to arrive at the exact answer $18\pi$.
    *   **3 Marks**: Correctly splits the integral and correctly integrates both parts, but makes a minor arithmetic error in the final step.
    *   **2 Marks**: Correctly splits the integral and identifies that the first part is odd (0), but fails to correctly evaluate the semicircle integral.
    *   **1 Mark**: Shows understanding of splitting the integral but makes multiple algebraic or geometric errors.

---

## Part c

### 1. Explain briefly why $n(n+1)(n-1)$ is divisible by 6 for $n \in \mathbb{N}$. *(2 marks)*

#### Solution
Let $P = n(n+1)(n-1) = (n-1)n(n+1)$, which is the product of **three consecutive integers**.

1.  **Divisibility by 2**:
    In any sequence of consecutive integers, at least one must be even. Therefore, the product $P$ is divisible by $2$.
2.  **Divisibility by 3**:
    In any sequence of three consecutive integers, exactly one must be a multiple of $3$. Therefore, the product $P$ is divisible by $3$.

Since $2$ and $3$ have no common factors (they are coprime), by the statement provided in the question, the product $P$ must be divisible by $2 \times 3 = 6$.

---

### 2. Use proof by contradiction to prove that $n(n+1)(n-1)$ is not divisible by 30 if $n$ is of the form $n = 5m \pm 2$ for some integer $m$. *(3 marks)*

#### Solution
*   **Assumption**: Assume for contradiction that $P = n(n+1)(n-1)$ **is** divisible by $30$ when $n = 5m \pm 2$ for some $m \in \mathbb{Z}$.
    If $P$ is divisible by $30$, it must be divisible by $5$ (since $30 = 6 \times 5$ and $6, 5$ are coprime).
*   **Case 1: $n = 5m + 2$**:
    Substitute $n = 5m + 2$ into $P$:
    $$P = (5m + 2)(5m + 3)(5m + 1)$$
    Let's expand the last two factors: $(5m+3)(5m+1) = 25m^2 + 20m + 3$.
    $$P = (5m + 2)(25m^2 + 20m + 3)$$
    $$P = 5m(25m^2 + 20m + 3) + 2(25m^2 + 20m + 3)$$
    $$P = 5m(25m^2 + 20m + 3) + 50m^2 + 40m + 6$$
    $$P = 5 \big[ m(25m^2 + 20m + 3) + 10m^2 + 8m + 1 \big] + 1$$
    Let $k = m(25m^2 + 20m + 3) + 10m^2 + 8m + 1 \in \mathbb{Z}$.
    $$P = 5k + 1$$
    This leaves a remainder of $1$ when divided by $5$, meaning $P$ is **not** divisible by $5$. This contradicts our assumption.
*   **Case 2: $n = 5m - 2$**:
    Substitute $n = 5m - 2$ into $P$:
    $$P = (5m - 2)(5m - 1)(5m - 3)$$
    Expanding this similarly yields a form:
    $$P = 5j - 6 = 5(j - 2) + 4$$
    where $j \in \mathbb{Z}$. This leaves a remainder of $4$ when divided by $5$, meaning $P$ is **not** divisible by $5$. This again contradicts our assumption.

Since both cases lead to a contradiction, the assumption must be false. Hence, $n(n+1)(n-1)$ is not divisible by $30$ if $n = 5m \pm 2$.

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part c)
*   **Part c(1) — [2 Marks Total]**:
    *   **2 Marks**: Clearly explains that the expression represents 3 consecutive integers, which guarantees divisibility by both 2 and 3, and refers to the coprime rule to conclude divisibility by 6.
    *   **1 Mark**: Mentions consecutive integers and divisibility by 2 or 3, but fails to connect both to prove divisibility by 6.
*   **Part c(2) — [3 Marks Total]**:
    *   **3 Marks**: Formulates a complete proof by contradiction. Correctly assumes the product is divisible by 5, substitutes $n = 5m \pm 2$, algebraically expands the expression to show the remainder is non-zero (1 or 4), and states the contradiction.
    *   **2 Marks**: Formulates the contradiction, but makes an algebraic slip during expansion while still correctly showing that it cannot be a multiple of 5.
    *   **1 Mark**: Correctly sets up the initial assumption for contradiction but fails to complete the algebraic steps or case analysis.

---

## Part d
Write the negation of the statement:
$$\text{There exists a student who studies for her exams with an ATAR } < 90.$$
*(2 marks)*

### Solution
Let the statement be: $\exists s \in S : P(s) < 90$, where $S$ is the set of students and $P(s)$ is the ATAR of student $s$.
The negation is:
$$\neg \big( \exists s \in S : P(s) < 90 \big) \equiv \forall s \in S : P(s) \ge 90$$
In words:
$$\text{All students study for their exams with an ATAR } \ge 90.$$
*(Alternative: "Every student studies for her exams with an ATAR greater than or equal to 90.")*

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part d)
*   **[2 Marks Total]**:
    *   **2 Marks**: Correctly negates both the existential quantifier ("There exists" $\to$ "All" or "Every") and the inequality ($<$ $\to$ $\ge$).
    *   **1 Mark**: Negates only one part correctly (e.g. says "There does not exist a student with ATAR < 90" or "All students have ATAR > 90" omitting the boundary $\ge$).
