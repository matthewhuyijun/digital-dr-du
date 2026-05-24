#### (i)
In $\triangle ACF$, $W$ is the center of square $OABC$, so it is the midpoint of diagonal $AC$. $Z$ is the midpoint of interval $AF$.
By the Midpoint Theorem on $\triangle ACF$:

$$\vec{WZ} = \frac{1}{2}\vec{CF} = \frac{1}{2}\left(\vec{OF} - \vec{OC}\right)$$

We are given the position vectors $\vec{OC} = 2\mathbf{c}$ and $\vec{OF} = 2\mathbf{f}$:

$$\vec{WZ} = \frac{1}{2}\left(2\mathbf{f} - 2\mathbf{c}\right) = \mathbf{f} - \mathbf{c}$$

Similarly, in $\triangle ACD$, $W$ is the midpoint of $AC$ and $Y$ is the midpoint of $CD$.
By the Midpoint Theorem on $\triangle ACD$:

$$\vec{WY} = \frac{1}{2}\vec{AD} = \frac{1}{2}\left(\vec{OD} - \vec{OA}\right)$$

We are given the position vectors $\vec{OA} = 2\mathbf{a}$ and $\vec{OD} = 2\mathbf{d}$:

$$\vec{WY} = \frac{1}{2}\left(2\mathbf{d} - 2\mathbf{a}\right) = \mathbf{d} - \mathbf{a}$$

#### (ii)
Since $\triangle ADO \cong \triangle CFO$, the corresponding side lengths are equal:

$$AD = CF$$

From part (i), we have:

$$WY = |\vec{WY}| = \frac{1}{2}AD$$
$$WZ = |\vec{WZ}| = \frac{1}{2}CF$$

Since $AD = CF$, it follows immediately that:

$$WY = WZ$$

*(Shown)*

#### (iii)
Let $OC = 2c$ and $OD = 2d$ where $c = |\mathbf{c}|$ and $d = |\mathbf{d}|$.
Because $OABC$ is a square, the diagonal components $\mathbf{a}$ and $\mathbf{c}$ are perpendicular and have equal length, so $OA = OC \implies |\mathbf{a}| = |\mathbf{c}|$.
Similarly, for the square $ODEF$, $OD = OF \implies |\mathbf{d}| = |\mathbf{f}|$.

The angle between $\vec{OC}$ and $\vec{OD}$ is $\theta$. Thus:

$$\vec{OC} \cdot \vec{OD} = (2\mathbf{c}) \cdot (2\mathbf{d}) = 4 \mathbf{c} \cdot \mathbf{d} = 4 c d \cos \theta \implies \mathbf{c} \cdot \mathbf{d} = c d \cos \theta$$

Since $OABC$ and $ODEF$ are squares, the angles $\angle AOC = 90^\circ$ and $\angle DOF = 90^\circ$.
Thus, the angle between $\vec{OA}$ and $\vec{OF}$ is:

$$\angle AOF = 360^\circ - 90^\circ - 90^\circ - \theta = 180^\circ - \theta$$

Now consider the dot product of $\vec{OA}$ and $\vec{OF}$:

$$\vec{OA} \cdot \vec{OF} = (2\mathbf{a}) \cdot (2\mathbf{f}) = 4 \mathbf{a} \cdot \mathbf{f}$$

On the other hand:

$$\vec{OA} \cdot \vec{OF} = OA \cdot OF \cos(180^\circ - \theta) = (2a)(2f) (-\cos \theta) = -4 a f \cos \theta$$

Since $a = c$ and $f = d$:

$$4 \mathbf{a} \cdot \mathbf{f} = -4 c d \cos \theta \implies \mathbf{a} \cdot \mathbf{f} = -c d \cos \theta$$

Therefore:

$$\mathbf{a} \cdot \mathbf{f} = -(\mathbf{c} \cdot \mathbf{d})$$

*(Shown)*

#### (iv)
Consider the dot product of vectors $\vec{WY}$ and $\vec{WZ}$:

$$\vec{WY} \cdot \vec{WZ} = (\mathbf{d} - \mathbf{a}) \cdot (\mathbf{f} - \mathbf{c})$$
$$\quad = \mathbf{d} \cdot \mathbf{f} - \mathbf{d} \cdot \mathbf{c} - \mathbf{a} \cdot \mathbf{f} + \mathbf{a} \cdot \mathbf{c}$$

Using the result from part (iii), $\mathbf{a} \cdot \mathbf{f} = -\mathbf{c} \cdot \mathbf{d} = -\mathbf{d} \cdot \mathbf{c}$:

$$\vec{WY} \cdot \vec{WZ} = \mathbf{d} \cdot \mathbf{f} - \mathbf{d} \cdot \mathbf{c} - (-\mathbf{d} \cdot \mathbf{c}) + \mathbf{a} \cdot \mathbf{c}$$
$$\quad = \mathbf{d} \cdot \mathbf{f} + \mathbf{a} \cdot \mathbf{c}$$

Since $OABC$ is a square, the adjacent sides $OA$ and $OC$ are perpendicular, meaning $\vec{OA} \cdot \vec{OC} = 0$:

$$(2\mathbf{a}) \cdot (2\mathbf{c}) = 0 \implies \mathbf{a} \cdot \mathbf{c} = 0$$

Similarly, since $ODEF$ is a square, $OD \perp OF$:

$$(2\mathbf{d}) \cdot (2\mathbf{f}) = 0 \implies \mathbf{d} \cdot \mathbf{f} = 0$$

Substitute these back:

$$\vec{WY} \cdot \vec{WZ} = 0 + 0 = 0$$

This proves that $\vec{WY}$ and $\vec{WZ}$ are perpendicular ($\vec{WY} \perp \vec{WZ}$).

Since $WYXZ$ is a parallelogram, and we have shown that a pair of adjacent sides are equal in length ($WY = WZ$) and perpendicular ($\vec{WY} \cdot \vec{WZ} = 0$), the parallelogram $WYXZ$ is a square.