# Question 12 Solutions

## Part a
Find $\int \tan x \ln(\cos x) \, dx$. *(2 marks)*

### Solution
Let $f(x) = \ln(\cos x)$. 
Then the derivative is:
$$f'(x) = \frac{d}{dx} \big( \ln(\cos x) \big) = \frac{-\sin x}{\cos x} = -\tan x$$

Therefore, we can rewrite the integral in the form $\int -f'(x) f(x) \, dx$:
$$\int \tan x \ln(\cos x) \, dx = -\int (-\tan x) \ln(\cos x) \, dx = -\int f'(x) [f(x)]^1 \, dx$$

Applying the power rule for integration:
$$-\int f'(x) [f(x)]^1 \, dx = -\frac{[f(x)]^2}{2} + C = -\frac{\big(\ln(\cos x)\big)^2}{2} + C$$

---

## Part b
Explain geometrically why $\int_1^e \ln x \, dx + \int_0^1 e^x \, dx = e$. *(2 marks)*

### Solution
Since $y = \ln x$ and $y = e^x$ are inverse functions, their graphs are reflections of each other in the line $y = x$.

1. The first integral $\int_1^e \ln x \, dx$ represents the area bounded by the curve $y = \ln x$, the $x$-axis, and the vertical line $x = e$.
2. The second integral $\int_0^1 e^x \, dx$ represents the area under the curve $y = e^x$ from $x = 0$ to $x = 1$. By symmetry (as inverse functions), this is geometrically identical to the area bounded by the curve $y = \ln x$, the $y$-axis, and the horizontal line $y = 1$.

Combined, these two regions fit together perfectly to form a rectangle of width $e$ and height $1$:
* The bottom-left corner of the rectangle is at $(0,0)$.
* The top-right corner is at $(e,1)$.

Thus, the sum of the two areas is equal to the area of this bounding rectangle:
$$\text{Area} = \text{width} \times \text{height} = e \times 1 = e \text{ units}^2$$

### TikZ Code Representation
```latex
\begin{tikzpicture}[scale=1.5]
  % Draw axes
  \draw[->] (-0.5,0) -- (3.2,0) node[right] {$x$};
  \draw[->] (0,-0.5) -- (0,3.2) node[above] {$y$};
  
  % Draw line of symmetry y = x
  \draw[dashed, gray] (-0.2,-0.2) -- (3.0,3.0) node[right] {$y=x$};
  
  % Draw curves
  \draw[domain=0.36:2.718, samples=100, thick, blue] plot (\x, {ln(\x)}) node[right] {$y=\ln x$};
  \draw[domain=-0.5:1.1, samples=100, thick, red] plot (\x, {exp(\x)}) node[above] {$y=e^x$};
  
  % Shading area 1 (y = ln x under curve from 1 to e)
  \fill[blue, opacity=0.2, domain=1:2.718] (1,0) -- plot (\x, {ln(\x)}) -- (2.718,0) -- cycle;
  
  % Shading area 2 (y = e^x under curve from 0 to 1)
  \fill[red, opacity=0.2, domain=0:1] (0,0) -- plot (\x, {exp(\x)}) -- (1,0) -- (1,1) -- cycle;
  
  % Important points
  \node at (0,0) [below left] {$O$};
  \node at (1,0) [below] {$1$};
  \node at (2.718,0) [below] {$e$};
  \node at (0,1) [left] {$1$};
  \node at (0,2.718) [left] {$e$};
  \draw[dashed] (2.718,0) -- (2.718,1) -- (0,1);
  \draw[dashed] (1,0) -- (1,2.718) -- (0,2.718);
  \fill (2.718,1) circle (1pt) node[right] {$(e,1)$};
  \fill (1,2.718) circle (1pt) node[above left] {$(1,e)$};
\end{tikzpicture}
```

---

## Part c

### 1. Find the six roots of $z^6 = -1$ and plot them on an Argand diagram. *(2 marks)*
We can write $-1$ in polar form:
$$-1 = \cos \pi + i \sin \pi = 1\operatorname{cis}\pi$$

Let the roots be $z_k$ for $k = 1, 2, \dots, 6$. Applying De Moivre's Theorem, the roots are distributed evenly around the unit circle with a spacing of $\frac{2\pi}{6} = \frac{\pi}{3}$ radians ($60^\circ$):
$$z_k = \operatorname{cis}\left( \frac{\pi + 2\pi m}{6} \right) \quad \text{for } m = 0, 1, 2, 3, 4, 5$$

Choosing symmetric arguments to lie in $(-\pi, \pi]$:
* $z_1 = \operatorname{cis}\big(\frac{\pi}{6}\big) = \frac{\sqrt{3}}{2} + \frac{1}{2}i$
* $z_2 = \operatorname{cis}\big(\frac{\pi}{2}\big) = i$
* $z_3 = \operatorname{cis}\big(\frac{5\pi}{6}\big) = -\frac{\sqrt{3}}{2} + \frac{1}{2}i$
* $z_4 = \operatorname{cis}\big(\frac{7\pi}{6}\big) = \operatorname{cis}\big(-\frac{5\pi}{6}\big) = -\frac{\sqrt{3}}{2} - \frac{1}{2}i$
* $z_5 = \operatorname{cis}\big(\frac{3\pi}{2}\big) = \operatorname{cis}\big(-\frac{\pi}{2}\big) = -i$
* $z_6 = \operatorname{cis}\big(\frac{11\pi}{6}\big) = \operatorname{cis}\big(-\frac{\pi}{6}\big) = \frac{\sqrt{3}}{2} - \frac{1}{2}i$

### TikZ Code Representation (Roots on Unit Circle)
```latex
\begin{tikzpicture}[scale=2]
  % Draw Argand grid
  \draw[->] (-1.5,0) -- (1.5,0) node[right] {$\operatorname{Re}(z)$};
  \draw[->] (0,-1.5) -- (0,1.5) node[above] {$\operatorname{Im}(z)$};
  \draw[dashed, gray] (0,0) circle (1);
  \node at (0,0) [below left] {$O$};
  
  % Draw roots
  \foreach \angle/\name/\pos in {30/z_1/above right, 90/z_2/above right, 150/z_3/above left, 210/z_4/below left, 270/z_5/below right, 330/z_6/below right} {
    \fill (\angle:1) circle (1.5pt);
    \draw[->,>=stealth,thin,blue] (0,0) -- (\angle:1);
    \node at (\angle:1) [\pos] {$\name$};
  }
  
  % Label angle pi/6
  \draw[dashed] (0,0) -- (30:1.3);
  \draw[->] (0.3,0) arc (0:30:0.3);
  \node at (15:0.4) [right] {$\frac{\pi}{6}$};
\end{tikzpicture}
```

### 2. Hence, or otherwise, find the four roots of $z^4 - z^2 + 1 = 0$. *(2 marks)*
Note the algebraic factorization:
$$(z^2 + 1)(z^4 - z^2 + 1) = z^6 + 1$$

Therefore, the equation $z^6 + 1 = 0$ (which is $z^6 = -1$) can be factored as:
$$(z^2 + 1)(z^4 - z^2 + 1) = 0$$

The roots of $z^2 + 1 = 0$ are:
$$z = \pm i$$

These correspond exactly to $z_2 = i$ and $z_5 = -i$ from our six roots in part (i).
By the "Hence" instruction, the roots of $z^4 - z^2 + 1 = 0$ must be the remaining four roots of $z^6 = -1$:
$$\text{Roots} = \{z_1, z_3, z_4, z_6\}$$

In Cartesian form:
$$z = \pm \frac{\sqrt{3}}{2} \pm \frac{1}{2}i$$

---

## Part d

### 1. Find the complex number $z_1$ in Cartesian form. *(2 marks)*
Given:
* $z_2 = \sqrt{3} + i$
* $z_3 = 4\sqrt{3} + 4i = 4(\sqrt{3} + i) = 4z_2$
* Dimensions are such that $2 Z_1Z_2 = Z_2Z_3 \implies |z_1 - z_2| = \frac{1}{2} |z_3 - z_2|$

Since $Z_1Z_2Z_3Z_4$ is a rectangle, the vector $\vec{Z_2Z_1}$ is perpendicular to the vector $\vec{Z_2Z_3}$. Going anticlockwise, we rotate $\vec{Z_2Z_3}$ by $+90^\circ$ ($+\frac{\pi}{2}$) and scale by half to obtain $\vec{Z_2Z_1}$:
$$z_1 - z_2 = \frac{1}{2} i (z_3 - z_2)$$

Substitute $z_3 - z_2 = (4\sqrt{3} + 4i) - (\sqrt{3} + i) = 3\sqrt{3} + 3i$:
$$z_1 - z_2 = \frac{1}{2} i (3\sqrt{3} + 3i) = \frac{3\sqrt{3}}{2}i - \frac{3}{2}$$

Thus:
$$z_1 = z_2 - \frac{3}{2} + \frac{3\sqrt{3}}{2}i = (\sqrt{3} - \frac{3}{2}) + i\left(1 + \frac{3\sqrt{3}}{2}\right)$$

---

### 2. Find the complex number $z_4$ in Cartesian form. *(2 marks)*
Since $Z_1Z_2Z_3Z_4$ is a rectangle (and hence a parallelogram), the diagonals $Z_1Z_3$ and $Z_2Z_4$ bisect each other. This means their midpoints are identical:
$$\frac{z_1 + z_3}{2} = \frac{z_2 + z_4}{2} \implies z_4 = z_1 + z_3 - z_2$$

Substitute the values:
$$z_4 = \left[ (\sqrt{3} - \frac{3}{2}) + i\left(1 + \frac{3\sqrt{3}}{2}\right) \right] + [4\sqrt{3} + 4i] - [\sqrt{3} + i]$$

Grouping the real and imaginary parts:
* **Real part**: $(\sqrt{3} - \frac{3}{2}) + 4\sqrt{3} - \sqrt{3} = 4\sqrt{3} - \frac{3}{2}$
* **Imaginary part**: $\left(1 + \frac{3\sqrt{3}}{2}\right) + 4 - 1 = 4 + \frac{3\sqrt{3}}{2}$

Thus:
$$z_4 = \left(4\sqrt{3} - \frac{3}{2}\right) + i\left(4 + \frac{3\sqrt{3}}{2}\right)$$

---

### 3. Prove that $\arg\left(\frac{z_4 - z_2}{z_3 - z_1}\right) = \tan^{-1}\frac{4}{3}$. *(3 marks)*

From the geometry of the rectangle:
* The vector $z_4 - z_2$ represents the diagonal $\vec{Z_2Z_4}$.
* The vector $z_3 - z_1$ represents the diagonal $\vec{Z_1Z_3}$.

Let $\theta$ be the angle between the two diagonals:
$$\arg\left(\frac{z_4 - z_2}{z_3 - z_1}\right) = \arg(z_4 - z_2) - \arg(z_3 - z_1) = \theta$$

Consider the rectangle centered at the origin of its own local coordinates:
* Width of the rectangle $w = Z_2Z_3 = |z_3 - z_2| = |3\sqrt{3} + 3i| = \sqrt{27 + 9} = 6$.
* Height of the rectangle $h = Z_1Z_2 = \frac{1}{2} w = 3$.

Let $\alpha$ be the angle of the diagonal with the horizontal side:
$$\tan \alpha = \frac{\text{height}/2}{\text{width}/2} = \frac{h}{w} = \frac{3}{6} = \frac{1}{2}$$

From the isosceles triangles formed by the diagonals at the center of the rectangle:
$$\theta = 2\alpha$$

Applying the double angle formula for tangent:
$$\tan \theta = \tan (2\alpha) = \frac{2\tan \alpha}{1 - \tan^2 \alpha} = \frac{2(1/2)}{1 - (1/2)^2} = \frac{1}{1 - 1/4} = \frac{1}{3/4} = \frac{4}{3}$$

Since $\theta$ is acute:
$$\theta = \tan^{-1}\frac{4}{3}$$

Therefore:
$$\arg\left(\frac{z_4 - z_2}{z_3 - z_1}\right) = \tan^{-1}\frac{4}{3} \quad \text{[Q.E.D.]}$$

### TikZ Code Representation (Rectangle Geometry)
```latex
\begin{tikzpicture}[scale=1.2]
  % Draw a standard rectangle representing Z1Z2Z3Z4
  \draw[thick] (-3,-1.5) coordinate (Z2) 
    -- (-3,1.5) coordinate (Z1) 
    -- (3,1.5) coordinate (Z4) 
    -- (3,-1.5) coordinate (Z3) -- cycle;
    
  % Draw diagonals
  \draw[dashed, blue] (Z2) -- (Z4);
  \draw[dashed, red] (Z1) -- (Z3);
  
  % Midpoint / intersection
  \coordinate (O) at (0,0);
  \fill (O) circle (1.5pt) node[below] {$M$};
  
  % Annotate dimensions
  \draw[<->] (-3,-1.8) -- (3,-1.8) node[midway, below] {$\text{Width } w = 6$};
  \draw[<->] (-3.3,-1.5) -- (-3.3,1.5) node[midway, left] {$\text{Height } h = 3$};
  
  % Labels
  \node[above left] at (Z1) {$Z_1$};
  \node[below left] at (Z2) {$Z_2$};
  \node[below right] at (Z3) {$Z_3$};
  \node[above right] at (Z4) {$Z_4$};
  
  % Diagonals angles
  \draw[->] (0.8,0) arc (0:26.5:0.8);
  \node at (13:1.0) {$\alpha$};
  \draw[->] (-0.8,0) arc (180:206.5:0.8);
  \node at (193:1.0) {$\alpha$};
  
  % Central angle theta
  \draw[->] (0.5,0.25) arc (26.5:153.5:0.5);
  \node at (90:0.7) {$\theta = 2\alpha$};
\end{tikzpicture}
```
