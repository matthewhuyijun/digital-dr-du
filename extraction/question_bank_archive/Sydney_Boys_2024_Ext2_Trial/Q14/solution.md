# Question 14 Solutions

## Part (a)

### (i) Show that the equation of the trajectory of $P$ is $y = x - \frac{gx^2}{V^2}$ [2 Marks]

From the given position vector:
\[ x(t) = \frac{Vt}{\sqrt{2}} \implies t = \frac{\sqrt{2}x}{V} \]
And:
\[ y(t) = \frac{Vt}{\sqrt{2}} - \frac{1}{2}gt^2 \]

Substitute the expression for $t$ into $y(t)$:
\[ y = \frac{V}{\sqrt{2}}\left(\frac{\sqrt{2}x}{V}\right) - \frac{1}{2}g\left(\frac{\sqrt{2}x}{V}\right)^2 \]
\[ y = x - \frac{1}{2}g\left(\frac{2x^2}{V^2}\right) \]
\[ y = x - \frac{gx^2}{V^2} \]
Thus, the equation of the trajectory is shown.

---

### (ii) Show that if the particle just touches the roof then $V(\tan\alpha - 1) = -2\sqrt{bg}$ [4 Marks]

The roof of the barn is given by:
\[ y = x\tan\alpha + b \]

If the particle "just touches" the roof, the parabolic trajectory and the linear roof line must have exactly one point of intersection (tangency).
Equating the two curves:
\[ x - \frac{gx^2}{V^2} = x\tan\alpha + b \]
\[ \frac{g}{V^2}x^2 + (\tan\alpha - 1)x + b = 0 \]

Since the path is tangent to the roof, this quadratic in $x$ must have a double root, meaning its discriminant ($\Delta$) is zero:
\[ \Delta = B^2 - 4AC = 0 \]
\[ (\tan\alpha - 1)^2 - 4\left(\frac{g}{V^2}\right)b = 0 \]
\[ (\tan\alpha - 1)^2 = \frac{4bg}{V^2} \]
Taking the square root of both sides:
\[ \tan\alpha - 1 = \pm\frac{2\sqrt{bg}}{V} \]

To choose the correct sign, we analyze the physical context:
- The particle is projected in the positive $x$-direction ($x > 0$).
- The x-coordinate of the touch point is the double root of the quadratic:
  \[ x = -\frac{B}{2A} = -\frac{\tan\alpha - 1}{2\frac{g}{V^2}} = \frac{V^2(1 - \tan\alpha)}{2g} \]
- For this touching point to occur in the direction of motion ($x > 0$), we must have:
  \[ 1 - \tan\alpha > 0 \implies \tan\alpha - 1 < 0 \]
Therefore, we must choose the negative sign:
\[ \tan\alpha - 1 = -\frac{2\sqrt{bg}}{V} \]
Multiplying both sides by $V$:
\[ V(\tan\alpha - 1) = -2\sqrt{bg} \]

---

### (iii) Find the time after projection at which touching takes place [2 Marks]

The x-coordinate of the touch point is:
\[ x = \frac{V^2(1 - \tan\alpha)}{2g} \]

Since the horizontal motion is given by $x = \frac{Vt}{\sqrt{2}}$:
\[ \frac{Vt}{\sqrt{2}} = \frac{V^2(1 - \tan\alpha)}{2g} \]
Solve for $t$:
\[ t = \frac{\sqrt{2}}{V} \cdot \frac{V^2(1 - \tan\alpha)}{2g} = \frac{V(1 - \tan\alpha)}{\sqrt{2}g}\text{ seconds} \]

---

## Part (b)

### (i) Prove by induction that the shape $ABCD$ can be fully covered by trapezium tiles [5 Marks]

Let $S_n$ denote the statement that the shape $ABCD$ formed by an equilateral triangle of side length $2^n$ with an equilateral triangle of side length 1 removed from a corner can be fully covered by trapezium tiles of side length 1.

![Trapezium and Shape](file:///Users/matthew/Digital%20Maths%20Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/Q14/Q14_diagram_1.svg)

**Base Case:** Prove $S_1$ is true.
For $n = 1$, the shape is an equilateral triangle of side length $2^1 = 2$ with one corner of side length 1 removed.
- An equilateral triangle of side length 2 consists of exactly 4 equilateral triangles of side length 1.
- Removing 1 unit corner triangle leaves exactly 3 unit equilateral triangles arranged in a trapezium shape.
- This shape is exactly covered by 1 trapezium tile.
Hence, $S_1$ is true.

**Induction Hypothesis:** Assume that $S_k$ is true, i.e., a triangle of side length $2^k$ with 1 unit corner removed can be covered by trapezium tiles.

**Inductive Step:** Show $S_{k+1}$ is true.
Consider a triangle of side length $2^{k+1}$ with one corner of size 1 removed (say, the top corner).
- An equilateral triangle of side length $2^{k+1}$ can be partitioned into 4 smaller equilateral triangles of side length $2^k$:
  1. The top triangle (pointing upwards)
  2. The bottom-left triangle (pointing upwards)
  3. The bottom-right triangle (pointing upwards)
  4. The center triangle (pointing downwards)
  
- The removed corner of size 1 is located in the top triangle of side length $2^k$. By the induction hypothesis, this top triangle (with the corner removed) can be fully covered by trapezium tiles.
- The other three triangles of side length $2^k$ (bottom-left, bottom-right, and center) meet at the center point of the large triangle.
- We place exactly **one trapezium tile of side length 1** at this central junction such that it covers:
  - The top-right corner of the bottom-left triangle.
  - The top-left corner of the bottom-right triangle.
  - The bottom corner of the center (downward-pointing) triangle.
- By placing this single tile, each of the three remaining sub-triangles of side length $2^k$ now has exactly one corner of size 1 covered (which is mathematically equivalent to having it removed).
- By the induction hypothesis, each of these three sub-triangles of side length $2^k$ with one corner removed can be fully covered by trapezium tiles.

Thus, the entire shape of side length $2^{k+1}$ with one corner removed is fully covered by trapezium tiles.
Therefore, $S_{k+1}$ is true.

By the principle of mathematical induction, the statement is true for all positive integers $n \ge 1$.

---

### (ii) Hexagon covering and number of tiles [4 Marks]

A regular hexagon of side length $2^n$ can be partitioned into 6 equilateral triangles of side length $2^n$ sharing a central vertex.
- The 6 central corners of side length 1 of these 6 triangles meet at the center of the hexagon to form a regular hexagon of side length 1.
- A regular hexagon of side length 1 consists of 6 unit equilateral triangles, which can be divided exactly into 2 trapezium tiles.
- By placing 2 trapezium tiles at the center, we cover exactly one corner of size 1 from each of the 6 large equilateral triangles of side length $2^n$.
- Now, each of the 6 remaining large triangles of side length $2^n$ has exactly one corner of size 1 covered.
- By part (i), each of these 6 shapes can be fully covered by trapezium tiles.
Therefore, the regular hexagon of side length $2^n$ can be fully covered by these trapezium tiles.

#### Determine the number of tiles required:
Let $N(n)$ be the number of tiles required to cover the shape $ABCD$ of side length $2^n$ with one corner removed.
From our induction step in part (i), we have the recurrence:
\[ N(k+1) = 4N(k) + 1 \quad \text{with } N(1) = 1 \]
Solving this recurrence relation:
\[ N(n) = 1 + 4 + 4^2 + \dots + 4^{n-1} = \frac{4^n - 1}{3} \]

For the regular hexagon of side length $2^n$, we used 2 central tiles and 6 of these corner-removed shapes:
\[ T = 6N(n) + 2 = 6\left(\frac{4^n - 1}{3}\right) + 2 = 2(4^n - 1) + 2 = 2 \cdot 4^n \]
Thus, the number of tiles required is:
\[ 2 \cdot 4^n \quad (\text{or } 2^{2n+1}) \]

---

## Part (c)

### (i) Show that $P$ lies on $OC$ [3 Marks]

Let $O$ be the origin $\vec{0}$.
The parallelogram $OACB$ has:
- $\vec{OA} = \vec{a}$
- $\vec{OB} = \vec{b}$
- $\vec{OC} = \vec{OA} + \vec{OB} = \vec{a} + \vec{b}$

![Parallelogram Vectors](file:///Users/matthew/Digital%20Maths%20Tutoring/digital-dr-du/question_bank/Sydney_Boys_2024_Ext2_Trial/Q14/Q14_diagram_2.svg)

We are given:
- $OM = \frac{1}{5} OA \implies \vec{OM} = \frac{1}{5}\vec{a}$
- $MP = \frac{1}{6} MB \implies \vec{MP} = \frac{1}{6}\vec{MB}$

Express $\vec{MB}$ in terms of vectors:
\[ \vec{MB} = \vec{OB} - \vec{OM} = \vec{b} - \frac{1}{5}\vec{a} \]

Now, find the position vector of $P$, $\vec{OP}$:
\[ \vec{OP} = \vec{OM} + \vec{MP} = \vec{OM} + \frac{1}{6}\vec{MB} \]
\[ \vec{OP} = \frac{1}{5}\vec{a} + \frac{1}{6}\left(\vec{b} - \frac{1}{5}\vec{a}\right) \]
\[ \vec{OP} = \frac{1}{5}\vec{a} + \frac{1}{6}\vec{b} - \frac{1}{30}\vec{a} \]
\[ \vec{OP} = \left(\frac{6}{30} - \frac{1}{30}\right)\vec{a} + \frac{1}{6}\vec{b} \]
\[ \vec{OP} = \frac{5}{30}\vec{a} + \frac{1}{6}\vec{b} = \frac{1}{6}\vec{a} + \frac{1}{6}\vec{b} \]
\[ \vec{OP} = \frac{1}{6}(\vec{a} + \vec{b}) = \frac{1}{6}\vec{OC} \]

Since $\vec{OP}$ is a scalar multiple of $\vec{OC}$ ($\vec{OP} = \frac{1}{6}\vec{OC}$), the point $P$ lies on the line segment $OC$.

---

### (ii) State the ratio of length $OP : PC$ [1 Mark]

Since $\vec{OP} = \frac{1}{6}\vec{OC}$:
- The length $OP = \frac{1}{6} OC$
- The length $PC = OC - OP = \frac{5}{6} OC$

Therefore, the ratio of lengths is:
\[ OP : PC = 1 : 5 \]
