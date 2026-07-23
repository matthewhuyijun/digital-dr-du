<br><hr>

**Scenario D: Typed Solution**

$$
\begin{align*}
\frac{dP}{dt} &= P(100 - P) \\
\frac{dt}{dP} &= \frac{1}{P(100 - P)} \\
dt &= \frac{1}{P(100 - P)} dP \\
\int dt &= \int \frac{1}{100} \left( \frac{1}{P} + \frac{1}{100 - P} \right) dP \\
\int 100 dt &= \int \left( \frac{1}{P} + \frac{1}{100 - P} \right) dP \\
100t + C &= \ln |P| - \ln |100 - P| \\
100t + C &= \ln \frac{P}{100 - P} \\
Ae^{100t} &= \frac{P}{100 - P}
\end{align*}
$$
when $t = 0$, $P = 10$
$$
\begin{align*}
A &= \frac{10}{90} = \frac{1}{9} \\
\frac{1}{9} e^{100t} &= \frac{P}{100 - P} \\
e^{100t}(100 - P) &= 9P \\
100e^{100t} - Pe^{100t} &= 9P \\
100e^{t} &= P(9 + e^{100t}) \\
P &= \frac{100e^{t}}{9 + e^{100t}}
\end{align*}
$$
*(Note: There is a typo in the second last line of the solution where it says $100e^t$ instead of $100e^{100t}$, but the final line is correct as $P = \frac{100e^{100t}}{9 + e^{100t}}$)*

**Marking Guidelines**
* 3 marks
* 1st mark for correct integration
* 2nd mark for correct substitution to find $A$ (or $C$)

<hr><br>
