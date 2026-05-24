#### (i)
Since $X \sim \text{Bin}(4, p)$:

$$P(X = 4) = \binom{4}{4} p^4 (1-p)^0 = p^4$$

We are given $P(X = 4) = 0.0081$:

$$p^4 = 0.0081 \implies p = (0.0081)^{1/4} = 0.3$$

*(Or using $P(X = 0) = (1-p)^4 = 0.2401 \implies 1-p = 0.7 \implies p = 0.3$)*

#### (ii)
Using $p = 0.3$ and $q = 0.7$:

$$a = P(X = 1) = \binom{4}{1} (0.3)^1 (0.7)^3 = 4 \times 0.3 \times 0.343 = 0.4116$$
$$b = P(X = 2) = \binom{4}{2} (0.3)^2 (0.7)^2 = 6 \times 0.09 \times 0.49 = 0.2646$$

*(Alternatively, since the sum of probabilities is 1: $b = 1 - (0.2401 + 0.4116 + 0.0756 + 0.0081) = 0.2646$)*

#### (iii)
The variance of a binomial distribution is given by:

$$\text{Var}(X) = npq$$
$$\text{Var}(X) = 4 \times 0.3 \times 0.7 = 0.84$$

#### (iv)
$$P(X \ge 3) = P(X = 3) + P(X = 4)$$
$$\quad = 0.0756 + 0.0081 = 0.0837$$