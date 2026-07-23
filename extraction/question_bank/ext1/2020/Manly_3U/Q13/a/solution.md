> <br>
> **Note:** The following is a typed transcript of the original solution.
>
> $$
> \int_0^1 x \sqrt{1-x} \ dx
> $$
>
> let $u = 1 - x \therefore x = 1 - u$
>
> $$
> \begin{align*}
> du &= -dx \\
> x &= 0 \implies u = 1 \\
> x &= 1 \implies u = 0
> \end{align*}
> $$
>
> $$
> \begin{align*}
> &= \int_1^0 (1 - u)\sqrt{u} \cdot -du \\
> &= \int_0^1 (1 - u)\sqrt{u} \ du \\
> &= \int_0^1 u^{\frac{1}{2}} - u^{\frac{3}{2}} \ du \\
> &= \left[ \frac{2}{3}u^{\frac{3}{2}} - \frac{2}{5}u^{\frac{5}{2}} \right]_0^1 \\
> &= \left( \frac{2}{3} - \frac{2}{5} \right) - 0 \\
> &= \left( \frac{10}{15} - \frac{6}{15} \right) = \frac{4}{15}
> \end{align*}
> $$
>
> ### Marking Guidelines
> - **3 marks**: correct solution
> - **2 marks**: correct integration
> - **1 mark**:
>   - Correct transformed integral with incorrect limits
>   - Incorrect transformed integral with correct limits
