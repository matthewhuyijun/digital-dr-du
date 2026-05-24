# Question 15 Solutions & Marking Guidelines

## Part a

### 1. Prove that $\tan^{-1}(k+1) - \tan^{-1}k = \tan^{-1}\left(\frac{1}{k(k+1)+1}\right)$ for $k = 1, 2, 3, \dots$ *(2 marks)*

#### Solution
Let $\alpha = \tan^{-1}(k+1)$ and $\beta = \tan^{-1}k$.
This implies:
$$\tan\alpha = k+1 \quad \text{and} \quad \tan\beta = k$$
We want to find $\tan(\alpha - \beta)$ using the compound angle identity:
$$\tan(\alpha - \beta) = \frac{\tan\alpha - \tan\beta}{1 + \tan\alpha\tan\beta}$$
Substitute the expressions for $\tan\alpha$ and $\tan\beta$:
$$\tan(\alpha - \beta) = \frac{(k+1) - k}{1 + (k+1)k} = \frac{1}{k(k+1) + 1}$$
Since $\alpha, \beta \in \left(0, \frac{\pi}{2}\right)$ and $\alpha > \beta$, the angle $\alpha - \beta$ is in the first quadrant. Taking the inverse tangent:
$$\alpha - \beta = \tan^{-1}\left(\frac{1}{k(k+1) + 1}\right)$$
Substitute back $\alpha$ and $\beta$:
$$\tan^{-1}(k+1) - \tan^{-1}k = \tan^{-1}\left(\frac{1}{k(k+1)+1}\right) \quad \text{[Q.E.D.]}$$

---

### 2. Hence prove that $\lim_{n\to\infty} \left[ \sum_{k=1}^n \tan^{-1}\left(\frac{1}{k(k+1)+1}\right) \right] = \frac{\pi}{4}$. *(3 marks)*

#### Solution
Let $S_n$ be the finite sum:
$$S_n = \sum_{k=1}^n \tan^{-1}\left(\frac{1}{k(k+1)+1}\right)$$
Using the identity from part (1), we can rewrite each term:
$$S_n = \sum_{k=1}^n \big[ \tan^{-1}(k+1) - \tan^{-1}k \big]$$
Expand this sum to observe the **telescoping pattern**:
$$S_n = \big( \tan^{-1}2 - \tan^{-1}1 \big) + \big( \tan^{-1}3 - \tan^{-1}2 \big) + \big( \tan^{-1}4 - \tan^{-1}3 \big) + \dots + \big( \tan^{-1}(n+1) - \tan^{-1}n \big)$$
All intermediate terms cancel out, leaving only the first negative and last positive terms:
$$S_n = \tan^{-1}(n+1) - \tan^{-1}1$$
Since $\tan^{-1}1 = \frac{\pi}{4}$:
$$S_n = \tan^{-1}(n+1) - \frac{\pi}{4}$$
Now, take the limit as $n \to \infty$:
$$\lim_{n\to\infty} S_n = \lim_{n\to\infty} \left[ \tan^{-1}(n+1) - \frac{\pi}{4} \right]$$
As $n \to \infty$, $n+1 \to \infty \implies \tan^{-1}(n+1) \to \frac{\pi}{2}$. Thus:
$$\lim_{n\to\infty} S_n = \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4} \quad \text{[Q.E.D.]}$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part a)
*   **Part a(1) — [2 Marks Total]**:
    *   **2 Marks**: Correctly sets up compound angle parameters, calculates $\tan(\alpha-\beta) = \frac{1}{k^2+k+1}$, and concludes using inverse functions.
    *   **1 Mark**: Sets up $\alpha, \beta$ but makes an arithmetic error during the expansion of the denominator.
*   **Part a(2) — [3 Marks Total]**:
    *   **3 Marks**: Correctly writes the sum in terms of the identity, explicitly shows the telescoping cancellation, evaluates $S_n = \tan^{-1}(n+1) - \tan^{-1}1$, and takes the limit as $n\to\infty$ to get $\frac{\pi}{4}$.
    *   **2 Marks**: Shows telescoping sum and gets $S_n = \tan^{-1}(n+1) - \tan^{-1}1$, but makes an error in taking the limit or evaluating $\tan^{-1}1$.
    *   **1 Mark**: Shows understanding of using telescoping sum but fails to expand it correctly.

---

## Part b
A box jellyfish is floating on the ocean surface. At 11am, it is 3m below the wharf. At 1pm, high tide occurs and it is 1m below the wharf. Low tide occurs at 7pm. Assume it is moving in simple harmonic motion.

### 1. Find the period. *(2 marks)*

#### Solution
*   **High Tide**: Occurs at 1pm.
*   **Low Tide**: Occurs at 7pm.
*   The time interval between consecutive high tide and low tide is **half a period** ($T/2$):
    $$\frac{T}{2} = 7\text{pm} - 1\text{pm} = 6\text{ hours}$$
*   Therefore, the full period $T$ is:
    $$T = 2 \times 6 = 12\text{ hours}$$

---

### 2. Find the amplitude. *(3 marks)*

#### Solution
*   Let the displacement $x(t)$ (in metres) be measured relative to the wharf, where $x = 0$ is the wharf level and down is negative.
*   The equation of motion for Simple Harmonic Motion is:
    $$x(t) = A\sin(nt + \epsilon) + C$$
    where $A$ is the amplitude, $n = \frac{2\pi}{T} = \frac{2\pi}{12} = \frac{\pi}{6}$ rad/hour, and $C$ is the center of motion.
*   **High Tide (Peak)**:
    Occurs at 1pm, which is $t = 2$ hours after 11am ($t = 0$). At high tide, the displacement is at its maximum:
    $$x_{max} = C + A = -1 \quad \text{(Equation 1)}$$
    Since the peak is at $t = 2$:
    $$n(2) + \epsilon = \frac{\pi}{2} \implies \frac{\pi}{6}(2) + \epsilon = \frac{\pi}{2} \implies \frac{\pi}{3} + \epsilon = \frac{\pi}{2} \implies \epsilon = \frac{\pi}{6}$$
    Thus, the displacement function is:
    $$x(t) = A\sin\left(\frac{\pi}{6}t + \frac{\pi}{6}\right) + C$$
*   **At 11am ($t = 0$)**:
    The displacement is 3m below the wharf ($x = -3$):
    $$-3 = A\sin\left(\frac{\pi}{6}(0) + \frac{\pi}{6}\right) + C$$
    $$-3 = A\sin\left(\frac{\pi}{6}\right) + C \implies -3 = \frac{A}{2} + C \quad \text{(Equation 2)}$$
*   **Solve the simultaneous equations**:
    Subtract Equation 2 from Equation 1:
    $$(C + A) - \left(C + \frac{A}{2}\right) = -1 - (-3)$$
    $$\frac{A}{2} = 2 \implies A = 4\text{ metres}$$
    Substitute $A = 4$ back into Equation 1:
    $$C + 4 = -1 \implies C = -5\text{ metres}$$
    Thus, the **amplitude is 4 metres** (and the center of motion is 5m below the wharf).

---

### 3. Find the first time after 11am that the tide is rising fastest. *(2 marks)*

#### Solution
*   In Simple Harmonic Motion, the velocity is at its **maximum** (tide rising fastest) when the particle passes through the **center of motion** ($x = C = -5$):
    $$x(t) = -5 \implies 4\sin\left(\frac{\pi}{6}t + \frac{\pi}{6}\right) - 5 = -5$$
    $$\sin\left(\frac{\pi}{6}t + \frac{\pi}{6}\right) = 0$$
    $$\frac{\pi}{6}t + \frac{\pi}{6} = 0, \pi, 2\pi, 3\pi, \dots$$
*   **Check velocity direction (rising tide means $v(t) > 0$)**:
    Differentiate $x(t)$ to find velocity $v(t)$:
    $$v(t) = x'(t) = \frac{4\pi}{6}\cos\left(\frac{\pi}{6}t + \frac{\pi}{6}\right) = \frac{2\pi}{3}\cos\left(\frac{\pi}{6}t + \frac{\pi}{6}\right)$$
    *   If $\frac{\pi}{6}t + \frac{\pi}{6} = \pi \implies \cos(\pi) = -1 < 0$ (tide is falling fastest).
    *   If $\frac{\pi}{6}t + \frac{\pi}{6} = 2\pi \implies \cos(2\pi) = 1 > 0$ (tide is rising fastest).
*   Solve for $t$:
    $$\frac{\pi}{6}t + \frac{\pi}{6} = 2\pi \implies \frac{\pi}{6}t = \frac{11\pi}{6} \implies t = 11\text{ hours}$$
*   $11\text{ hours}$ after 11am is **10pm**.
    Thus, the first time after 11am that the tide is rising fastest is **10pm**.

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part b)
*   **Part b(1) — [2 Marks Total]**:
    *   **2 Marks**: Correctly identifies that the time between high and low tide is half the period ($6\text{h}$), and calculates the full period $T = 12\text{h}$.
    *   **1 Mark**: States the period is 12 hours but offers no explanation/derivation.
*   **Part b(2) — [3 Marks Total]**:
    *   **3 Marks**: Formulates the SHM equations for $t=0$ and $t=2$ (peak), solves the simultaneous equations to get amplitude $A = 4$ and center $C = -5$.
    *   **2 Marks**: Sets up the correct equations but makes an arithmetic error in solving for $A$.
    *   **1 Mark**: Correctly identifies the peak displacement is $-1$ and starting displacement is $-3$ but fails to compile the SHM system.
*   **Part b(3) — [2 Marks Total]**:
    *   **2 Marks**: Identifies that maximum rising speed occurs at $x = C = -5$ with $v > 0$, solves for $t = 11$ hours, and converts to the correct time of 10pm.
    *   **1 Mark**: Identifies $x = -5$ but solves for $t = 5$ (which is 4pm, when tide is falling fastest) or makes an arithmetic error.

---

## Part c
By expanding $(1+i)^n$ in two different ways, show that $\binom{n}{0} - \binom{n}{2} + \binom{n}{4} - \binom{n}{6} + \dots = 2^{n/2} \cos\frac{n\pi}{4}$. *(3 marks)*

### Solution
1.  **Expansion Way 1: Binomial Theorem**:
    $$(1+i)^n = \binom{n}{0}(1)^n(i)^0 + \binom{n}{1}(1)^{n-1}(i)^1 + \binom{n}{2}(1)^{n-2}(i)^2 + \binom{n}{3}(1)^{n-3}(i)^3 + \dots$$
    $$(1+i)^n = \binom{n}{0} + \binom{n}{1}i - \binom{n}{2} - \binom{n}{3}i + \binom{n}{4} + \binom{n}{5}i - \binom{n}{6} - \dots$$
    Group the real and imaginary parts:
    $$\operatorname{Re}\big((1+i)^n\big) = \binom{n}{0} - \binom{n}{2} + \binom{n}{4} - \binom{n}{6} + \dots$$

2.  **Expansion Way 2: Polar Form & De Moivre**:
    Express $(1+i)$ in modulus-argument form:
    $$|1+i| = \sqrt{1^2 + 1^2} = \sqrt{2}$$
    $$\theta = \tan^{-1}\left(\frac{1}{1}\right) = \frac{\pi}{4}$$
    $$1+i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$$
    Now, apply De Moivre's Theorem:
    $$(1+i)^n = \left(\sqrt{2}\right)^n \left(\cos\frac{n\pi}{4} + i\sin\frac{n\pi}{4}\right) = 2^{n/2}\left(\cos\frac{n\pi}{4} + i\sin\frac{n\pi}{4}\right)$$
    Extract the real part:
    $$\operatorname{Re}\big((1+i)^n\big) = 2^{n/2}\cos\frac{n\pi}{4}$$

3.  **Equate the Real Parts**:
    $$\binom{n}{0} - \binom{n}{2} + \binom{n}{4} - \binom{n}{6} + \dots = 2^{n/2} \cos\frac{n\pi}{4} \quad \text{[Q.E.D.]}$$

---

### 🚨 Side Notes & Marking Guidelines for AI Vision Grading (Part c)
*   **[3 Marks Total]**:
    *   **3 Marks**: Correctly expands binomially and groups real parts, converts $1+i$ to polar form and applies De Moivre, and equates both real parts to complete the proof.
    *   **2 Marks**: Performs both expansions but makes a sign error in the real binomial grouping (e.g. gets all plus signs) or makes a calculation error in polar modulus ($\sqrt{2}$).
    *   **1 Mark**: Shows understanding of using binomial expansion and De Moivre but fails to equate real parts.
