# Question 16 Solutions & Marking Guidelines

## Part a

### Find $\int \frac{\cos x}{1+\cos x} \, dx$. *(3 marks)*

#### Solution
*   **Algebraic Manipulation**:
    Add and subtract $1$ in the numerator:
    $$\int \frac{\cos x}{1+\cos x} \, dx = \int \frac{\cos x + 1 - 1}{1+\cos x} \, dx$$
    $$\int \frac{\cos x + 1}{1+\cos x} \, dx - \int \frac{1}{1+\cos x} \, dx = \int 1 \, dx - \int \frac{1}{1+\cos x} \, dx = x - \int \frac{1}{1+\cos x} \, dx$$
*   **Evaluate the second integral $\int \frac{1}{1+\cos x} \, dx$ using Weierstrass ($t$-substitution)**:
    Let $t = \tan\frac{x}{2} \implies \,dx = \frac{2\,dt}{1+t^2}$ and $\cos x = \frac{1-t^2}{1+t^2}$.
    $$1+\cos x = 1 + \frac{1-t^2}{1+t^2} = \frac{1+t^2 + 1 - t^2}{1+t^2} = \frac{2}{1+t^2}$$
    Therefore:
    $$\int \frac{1}{1+\cos x} \, dx = \int \frac{1}{\frac{2}{1+t^2}} \times \frac{2\,dt}{1+t^2} = \int \frac{1+t^2}{2} \times \frac{2\,dt}{1+t^2} = \int 1 \, dt = t + C_1 = \tan\frac{x}{2} + C_1$$
*   **Combine results**:
    $$\int \frac{\cos x}{1+\cos x} \, dx = x - \tan\frac{x}{2} + C$$
    *(Alternative: Can also be integrated by multiplying numerator and denominator by $1-\cos x$, or using half-angle formulas $\cos x = 2\cos^2\frac{x}{2}-1$ to yield $x - \tan\frac{x}{2} + C$.)*

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part a)
*   **[3 Marks Total]**:
    *   **3 Marks**: Correctly splits the integral, applies Weierstrass or double-angle substitution to integrate the second part, and adds the constant of integration $C$ to arrive at the final answer $x - \tan\frac{x}{2} + C$.
    *   **2 Marks**: Correctly splits and substitutes, but makes a sign error or fails to integrate the second part correctly.
    *   **1 Mark**: Performs the algebraic splitting step but gets stuck on integrating the second part.

---

## Part b

### 1. Show that $\cos 4\theta = 8\cos^4 \theta - 8\cos^2 \theta + 1$ using any method. *(3 marks)*

#### Solution
Apply the double-angle formula for cosine ($\cos 2A = 2\cos^2 A - 1$):
$$\cos 4\theta = \cos\big(2(2\theta)\big) = 2\cos^2 2\theta - 1$$
Now, substitute $\cos 2\theta = 2\cos^2 \theta - 1$ into this expression:
$$\cos 4\theta = 2 \big( 2\cos^2 \theta - 1 \big)^2 - 1$$
Expand the squared term:
$$\big( 2\cos^2 \theta - 1 \big)^2 = 4\cos^4 \theta - 4\cos^2 \theta + 1$$
Substitute back:
$$\cos 4\theta = 2 \big( 4\cos^4 \theta - 4\cos^2 \theta + 1 \big) - 1$$
$$\cos 4\theta = 8\cos^4 \theta - 8\cos^2 \theta + 2 - 1$$
$$\cos 4\theta = 8\cos^4 \theta - 8\cos^2 \theta + 1 \quad \text{[Q.E.D.]}$$

---

### 2. Hence solve $16x^4 - 16x^2 + 1 = 0$. *(2 marks)*

#### Solution
Divide the equation by 2:
$$8x^4 - 8x^2 + \frac{1}{2} = 0 \implies 8x^4 - 8x^2 + 1 = \frac{1}{2}$$
Let $x = \cos\theta$ for $x \in [-1, 1]$:
$$8\cos^4 \theta - 8\cos^2 \theta + 1 = \frac{1}{2}$$
Using the identity from part (1):
$$\cos 4\theta = \frac{1}{2}$$
Solve for $\theta$ where $\theta \in [0, 2\pi]$ to get four unique roots:
$$4\theta = \pm\frac{\pi}{3} + 2k\pi \quad \text{for } k \in \mathbb{Z}$$
*   For $4\theta = \frac{\pi}{3} \implies \theta_1 = \frac{\pi}{12}$
*   For $4\theta = -\frac{\pi}{3} + 2\pi = \frac{5\pi}{3} \implies \theta_2 = \frac{5\pi}{12}$
*   For $4\theta = \frac{\pi}{3} + 2\pi = \frac{7\pi}{3} \implies \theta_3 = \frac{7\pi}{12}$
*   For $4\theta = -\frac{\pi}{3} + 4\pi = \frac{11\pi}{3} \implies \theta_4 = \frac{11\pi}{12}$

Thus, the four solutions to the equation are:
$$x = \cos\frac{\pi}{12}, \ \cos\frac{5\pi}{12}, \ \cos\frac{7\pi}{12}, \ \cos\frac{11\pi}{12}$$

---

### 3. Hence, or otherwise, find the exact values of $\cos\frac{\pi}{12}$ and $\cos\frac{5\pi}{12}$. *(2 marks)*

#### Solution
*   Let $y = x^2$ in the original equation $16x^4 - 16x^2 + 1 = 0$:
    $$16y^2 - 16y + 1 = 0$$
    Apply the quadratic formula to solve for $y$:
    $$y = \frac{-(-16) \pm \sqrt{(-16)^2 - 4(16)(1)}}{2(16)} = \frac{16 \pm \sqrt{256 - 64}}{32} = \frac{16 \pm \sqrt{192}}{32}$$
    $$\text{Since } \sqrt{192} = \sqrt{64 \times 3} = 8\sqrt{3}:$$
    $$y = \frac{16 \pm 8\sqrt{3}}{32} = \frac{2 \pm \sqrt{3}}{4}$$
*   Since $y = x^2$:
    $$x = \pm \sqrt{\frac{2 \pm \sqrt{3}}{4}} = \pm \frac{\sqrt{2 \pm \sqrt{3}}}{2}$$
*   Observe that $\cos\frac{\pi}{12}$ and $\cos\frac{5\pi}{12}$ are both **positive** (first quadrant) and $\cos\frac{\pi}{12} > \cos\frac{5\pi}{12}$:
    $$\cos\frac{\pi}{12} = \frac{\sqrt{2+\sqrt{3}}}{2} \quad \text{and} \quad \cos\frac{5\pi}{12} = \frac{\sqrt{2-\sqrt{3}}}{2}$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part b)
*   **Part b(1) — [3 Marks Total]**:
    *   **3 Marks**: Correctly applies $\cos 2A$ identity twice, expands the square term, and simplifies to show the result.
    *   **2 Marks**: Correctly applies identities but makes a sign error or expansion slip.
*   **Part b(2) — [2 Marks Total]**:
    *   **2 Marks**: Recognizes the link to $\cos 4\theta = \frac{1}{2}$ by dividing by 2, solves for the four angles, and states the four cosine roots.
    *   **1 Mark**: Links the equation to $\cos 4\theta = \frac{1}{2}$ but fails to find all four unique solutions.
*   **Part b(3) — [2 Marks Total]**:
    *   **2 Marks**: Uses the quadratic formula on $16(x^2)^2 - 16(x^2) + 1 = 0$ to get $x^2 = \frac{2\pm\sqrt{3}}{4}$, and identifies the positive roots matching the relative sizes of $\cos\frac{\pi}{12}$ and $\cos\frac{5\pi}{12}$.
    *   **1 Mark**: Correctly solves the quadratic for $x^2$ but fails to simplify or match to the correct cosine angles.

---

## Part c
A particle with acceleration $\ddot{x}$, displacement $x$ and velocity $v$ at time $t$ moves such that $x = 2v - \tan^{-1}v - 2 + \frac{\pi}{4}$. Initially the particle is at the origin and the velocity is 1.

### 1. Show that $v \frac{\,dv}{\,dx} = \frac{v(1+v^2)}{1+2v^2}$. *(2 marks)*

#### Solution
*   Differentiate $x$ with respect to $v$:
    $$\frac{\,dx}{\,dv} = \frac{d}{dv}\left(2v - \tan^{-1}v - 2 + \frac{\pi}{4}\right) = 2 - \frac{1}{1+v^2}$$
    $$\frac{\,dx}{\,dv} = \frac{2(1+v^2) - 1}{1+v^2} = \frac{2 + 2v^2 - 1}{1+v^2} = \frac{1+2v^2}{1+v^2}$$
*   By the chain rule (or reciprocal derivative):
    $$\frac{\,dv}{\,dx} = \frac{1}{\frac{\,dx}{\,dv}} = \frac{1+v^2}{1+2v^2}$$
*   Multiply by $v$:
    $$v \frac{\,dv}{\,dx} = \frac{v(1+v^2)}{1+2v^2} \quad \text{[Q.E.D.]}$$

---

### 2. Find the time taken for the particle to reach a velocity of 7. *(3 marks)*

#### Solution
*   Recall that acceleration $\ddot{x} = v\frac{\,dv}{\,dx} = \frac{\,dv}{\,dt}$. Therefore:
    $$\frac{\,dv}{\,dt} = \frac{v(1+v^2)}{1+2v^2}$$
    Taking the reciprocal:
    $$\frac{\,dt}{\,dv} = \frac{1+2v^2}{v(1+v^2)}$$
*   Integrate both sides with respect to $v$ from initial velocity $v = 1$ to final velocity $v = 7$:
    $$T = \int_1^7 \frac{1+2v^2}{v(1+v^2)} \, dv$$
*   **Use Partial Fractions**:
    $$\frac{1+2v^2}{v(1+v^2)} = \frac{A}{v} + \frac{Bv + C}{1+v^2}$$
    $$1+2v^2 \equiv A(1+v^2) + v(Bv + C) = (A+B)v^2 + Cv + A$$
    Equating coefficients:
    *   **Constant**: $A = 1$
    *   **$v$ coefficient**: $C = 0$
    *   **$v^2$ coefficient**: $A + B = 2 \implies 1 + B = 2 \implies B = 1$
    Thus:
    $$\frac{1+2v^2}{v(1+v^2)} = \frac{1}{v} + \frac{v}{1+v^2}$$
*   **Integrate**:
    $$T = \int_1^7 \left( \frac{1}{v} + \frac{v}{1+v^2} \right) \, dv = \left[ \ln|v| + \frac{1}{2}\ln(1+v^2) \right]_1^7$$
    $$T = \left( \ln 7 + \frac{1}{2}\ln(1+7^2) \right) - \left( \ln 1 + \frac{1}{2}\ln(1+1^2) \right)$$
    $$T = \left( \ln 7 + \frac{1}{2}\ln 50 \right) - \left( 0 + \frac{1}{2}\ln 2 \right)$$
    $$T = \ln 7 + \frac{1}{2}\big(\ln 50 - \ln 2\big) = \ln 7 + \frac{1}{2}\ln\left(\frac{50}{2}\right) = \ln 7 + \frac{1}{2}\ln 25$$
    Since $\frac{1}{2}\ln 25 = \ln\left(25^{1/2}\right) = \ln 5$:
    $$T = \ln 7 + \ln 5 = \ln(7 \times 5) = \ln 35$$
    Thus, the time taken is **$\ln 35$ seconds** (approximately $3.56$ seconds).

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part c)
*   **Part c(1) — [2 Marks Total]**:
    *   **2 Marks**: Correctly differentiates $x$ with respect to $v$, takes the reciprocal to find $\frac{\,dv}{\,dx}$, and multiplies by $v$ to complete the proof.
    *   **1 Mark**: Differentiates correctly but makes an algebraic mistake in the fraction inversion or algebraic simplification.
*   **Part c(2) — [3 Marks Total]**:
    *   **3 Marks**: Correctly links $\ddot{x} = \frac{\,dv}{\,dt}$, integrates $\int \frac{1+2v^2}{v(1+v^2)}\,dv$, performs partial fractions decomposition successfully, evaluates the integrals to log forms, substitutes limits from $1$ to $7$, and applies log laws to simplify to $\ln 35$.
    *   **2 Marks**: Performs partial fractions and integrates correctly, but makes an arithmetic error during limit substitution or log simplification.
    *   **1 Mark**: Identifies that they need to integrate the reciprocal of $\ddot{x}$ but fails to perform the partial fractions decomposition.
