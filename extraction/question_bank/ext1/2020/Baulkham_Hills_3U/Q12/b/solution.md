#### (i)
Separate variables in the logistic differential equation:

$$\frac{dN}{N(10000-N)} = k \, dt$$

Multiply both sides by 10000:

$$\frac{10000}{N(10000-N)} \, dN = 10000k \, dt$$

Use the given partial fraction decomposition:

$$\left( \frac{1}{N} + \frac{1}{10000-N} \right) dN = 10000k \, dt$$

Integrate both sides:

$$\int \left( \frac{1}{N} + \frac{1}{10000-N} \right) dN = \int 10000k \, dt$$
$$\ln N - \ln|10000 - N| = 10000kt + C$$
$$\ln\left(\frac{N}{10000-N}\right) = 10000kt + C$$

Use the initial condition $N(0) = 500$ at $t = 0$:

$$\ln\left(\frac{500}{10000-500}\right) = 10000k(0) + C$$
$$C = \ln\left(\frac{500}{9500}\right) = \ln\left(\frac{1}{19}\right)$$

So:

$$\ln\left(\frac{N}{10000-N}\right) = 10000kt + \ln\left(\frac{1}{19}\right)$$
$$\ln\left(\frac{N}{10000-N}\right) - \ln\left(\frac{1}{19}\right) = 10000kt$$
$$\ln\left(\frac{19N}{10000-N}\right) = 10000kt$$
$$\frac{19N}{10000-N} = e^{10000kt}$$

Reciprocate both sides:

$$\frac{10000-N}{19N} = e^{-10000kt}$$
$$10000 - N = 19N e^{-10000kt}$$
$$10000 = N(1 + 19e^{-10000kt})$$
$$N = \frac{10000}{1 + 19e^{-10000kt}}$$

*(Shown)*

#### (ii)
The fish population tripled during the first year, meaning at $t = 1$, $N = 3 \times 500 = 1500$.
Substitute $t = 1$ and $N = 1500$ into the population formula:

$$1500 = \frac{10000}{1 + 19e^{-10000k}}$$
$$1 + 19e^{-10000k} = \frac{10000}{1500} = \frac{20}{3}$$
$$19e^{-10000k} = \frac{17}{3}$$
$$e^{-10000k} = \frac{17}{57}$$
$$-10000k = \ln\left(\frac{17}{57}\right)$$
$$10000k = \ln\left(\frac{57}{17}\right) \implies k = \frac{1}{10000} \ln\left(\frac{57}{17}\right)$$

*(Shown)*

#### (iii)
We want to find $t$ when $N = 7000$:

$$7000 = \frac{10000}{1 + 19e^{-10000kt}}$$
$$1 + 19e^{-10000kt} = \frac{10}{7}$$
$$19e^{-10000kt} = \frac{3}{7}$$
$$e^{-10000kt} = \frac{3}{133}$$
$$-10000kt = \ln\left(\frac{3}{133}\right)$$
$$10000kt = \ln\left(\frac{133}{3}\right)$$

Substitute the value of $10000k = \ln\left(\frac{57}{17}\right)$:

$$t \ln\left(\frac{57}{17}\right) = \ln\left(\frac{133}{3}\right)$$
$$t = \frac{\ln(133/3)}{\ln(57/17)} \approx \frac{3.7932}{1.2099} \approx 3.1352 \text{ years}$$

Convert to months:

$$\text{Months} = 3.1352 \times 12 \approx 37.62 \text{ months}$$

To the nearest month, it will take **38 months** (or 3 years and 2 months).