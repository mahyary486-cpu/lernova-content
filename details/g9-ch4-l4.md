# Exponential Growth and Decay

A rumor spreads, a savings account earns interest, a new car loses value, and a medicine leaves the body. In each case the change in a step depends on the amount present, so the quantity does not change by the same number each time. It changes by the same factor each time. This is the pattern of exponential change, and it produces the fastest growth and the fastest decline of all the functions in this course.

## Key ideas

An exponential function has the form y = a x b^x. The number a is the starting value, which is the y-intercept because b^0 = 1. The number b is the growth factor, and it must be positive and not equal to 1. If b is greater than 1, the function models exponential growth, because each step multiplies the quantity by a number greater than 1. If b is between 0 and 1, it models exponential decay, because each step multiplies by a number smaller than 1.

The difference from a linear function is the key idea. A linear function adds the same amount at each step, so its graph is a straight line. An exponential function multiplies by the same factor at each step, so a growth graph rises faster and faster, and a decay graph falls toward the x-axis, getting closer but never touching it.

Many problems give a percent rate. For growth by a rate r, written as a decimal, the model is y = a(1 + r)^t, with growth factor 1 + r. For decay, it is y = a(1 - r)^t, with factor 1 - r. A 5% increase has a factor of 1.05, and a 20% decrease has a factor of 0.80. The factor is a number close to 1, and not the rate itself, because we keep the whole amount and add or remove a fraction of it. Compound interest, when interest is added once a year, is an example: A = P(1 + r)^t, where P is the starting amount, r is the annual rate and t is the number of years.

In calculations, the exponent comes before the multiplication by a, according to the order of operations. So 3(2)^4 = 3 x 16 = 48, and not 6^4.

<!--fx-->
## Figure
[[fig:us-exp-growth-decay~Two exponential graphs. y = 2^x rises faster and faster (growth, base greater than 1). y = (1/2)^x falls toward the x-axis (decay, base between 0 and 1). Both pass through (0, 1).]]

## Key formulas
Growth:
\[ y=a(1+r)^t \]
Decay:
\[ y=a(1-r)^t \]

## Worked examples

**Example 1: A town has 2,000 people and grows 3% per year. Find the population after 10 years.**
1. The growth factor is 1 + 0.03 = 1.03, so the model is P = 2000(1.03)^t.
2. For t = 10, use a calculator: 1.03^10 is about 1.3439.
3. The population is about 2000 x 1.3439 = 2,688 people.

**Example 2: A car worth $20,000 loses 15% of its value each year. What is it worth after 3 years?**
1. The decay factor is 1 - 0.15 = 0.85, so the model is V = 20000(0.85)^t.
2. Evaluate the power first: 0.85^3 = 0.614125.
3. Multiply: V = 20000 x 0.614125 = $12,282.50.

**Example 3: Is y = 5(0.5)^x growth or decay? Find y when x = 3.**
1. The factor 0.5 is between 0 and 1, so this is exponential decay.
2. For x = 3, calculate 0.5^3 = 0.125.
3. Then y = 5 x 0.125 = 0.625. The value is cut in half at every step.

## Common mistakes

Students often use the rate as the factor, writing 0.05 for 5% growth when the factor must be 1.05. Another mistake is to multiply a by b before applying the exponent, which treats 3(2)^4 as 6^4. The exponent applies to b alone. Some students treat decay as subtracting a fixed amount at each step, which would be a linear model. Finally, remember that the factor for a 20% decrease is 0.8, which is what remains, and not 0.2.
