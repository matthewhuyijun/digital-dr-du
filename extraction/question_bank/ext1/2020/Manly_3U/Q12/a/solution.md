> <br>
> **Note:** The following is a typed transcript of the original solution.
>
> $7^{2n-1} + 5$ is divisible by 12
>
> $7^{2n-1} - 5 = 12K$
>
> Let $n = 1$
>
> $\text{LHS} = 7^{2-1} + 5 = 12 \times 1$
> True for $n=1$
>
> Assume true for $n = k$
> $7^{2k-1} + 5 = 12M$, $M \text{ element of } \mathbb{Z}^+$
>
> RTP true for $n = k+1$
> $7^{2(k+1)-1} + 5 = 12P$, $P \text{ element of } \mathbb{Z}^+$
>
> $$
> \begin{align*}
> \text{LHS} &= 7^{2k+1} + 5 \\
> &= 7^2 \times 7^{2k-1} + 5 \\
> &= 49\{12M - 5\} + 5 \\
> &= 12 \times 49M - 49 \times 5 + 5 \\
> &= 12 \times 49M - 48 \times 5 \\
> &= 12\{49M - 4 \times 5\} \\
> &= 12P \text{ where } P \text{ element of } \mathbb{Z}^+
> \end{align*}
> $$
>
> ### Marking Guidelines
> - **3 Marks**: Correct solution
> - **2 Marks**: Correct answer for initial case and correct statements for n=k, n=k+1 and some relevant progress towards showing implication
> - **1 Mark**: Correct answer for initial case and correct statements for n=k & n=k+1
