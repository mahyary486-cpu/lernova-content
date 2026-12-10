# Laws of Exponents

Exponents are a short way to write repeated multiplication, and they appear throughout mathematics and science, from the area of a square to the growth of a population. Writing 2 x 2 x 2 x 2 x 2 x 2 x 2 x 2 as 2^8 is not only shorter, it also allows us to calculate with such products using a few simple laws. These laws are not arbitrary rules to memorize. Each one comes from counting factors, and seeing this makes them easy to remember and hard to confuse.

## Key ideas

In the expression a^n, the number a is the base and n is the exponent. It means that a is used as a factor n times, so 2^4 = 2 x 2 x 2 x 2 = 16. The exponent applies only to what is directly in front of it, which is the base, and this detail is the source of many errors.

The product rule says that when you multiply powers with the same base, you add the exponents: a^m x a^n = a^(m+n). The reason is that x^3 x x^2 = (x x x x x) x (x x x), which has 3 + 2 = 5 factors, so it equals x^5. The quotient rule says that when you divide powers with the same base, you subtract the exponents: a^m / a^n = a^(m-n), because the common factors cancel. The power-of-a-power rule says that (a^m)^n = a^(mn), since (x^2)^3 = x^2 x x^2 x x^2 = x^6, which has 2 x 3 factors. A power of a product applies the exponent to each factor, so (ab)^n = a^n x b^n, and a power of a quotient works the same way: (a/b)^n = a^n / b^n.

In an expression with coefficients and several variables, handle each part separately. Multiply or divide the numerical coefficients as ordinary numbers, and apply the exponent laws to each variable on its own. Variables with different bases, such as x and y, cannot be combined, because the laws only work when the bases are the same.

The role of parentheses is crucial. In (-2)^2 the base is -2, so the result is (-2) x (-2) = 4. In -2^2 the base is only 2, and the negative sign is applied after squaring, so the result is -4. The same care is needed with coefficients, because (3x)^2 = 9x^2, since both the 3 and the x are squared.

<!--fx-->
## Key formulas
Product rule:
\[ a^m\cdot a^n=a^{m+n} \]
Quotient rule:
\[ \frac{a^m}{a^n}=a^{m-n} \]
Power rule:
\[ (a^m)^n=a^{mn} \]

## Worked examples

**Example 1: Simplify (2x^3)(5x^4).**
1. Multiply the coefficients: 2 x 5 = 10.
2. Add the exponents of x, using the product rule: 3 + 4 = 7.
3. The result is 10x^7.

**Example 2: Simplify (3x^2 y)^3.**
1. Apply the exponent 3 to every factor inside the parentheses: 3^3 x (x^2)^3 x y^3.
2. Calculate each part: 3^3 = 27, and (x^2)^3 = x^6 by the power-of-a-power rule.
3. The result is 27x^6 y^3.

**Example 3: Simplify 12x^7 / (4x^2).**
1. Divide the coefficients: 12 / 4 = 3.
2. Subtract the exponents of x, using the quotient rule: 7 - 2 = 5.
3. The result is 3x^5.

## Common mistakes

A typical error is to multiply the exponents in the product rule, writing x^3 x x^2 = x^6, while the correct answer is x^5. The reverse error is to add the exponents in a power of a power, so that (x^3)^2 becomes x^5 instead of x^6. Another mistake is to add the bases, as in 2^3 x 2^4 = 4^7. The base stays the same, and the result is 2^7. Students also forget to raise the coefficient to the power, so (3x)^2 is written as 3x^2 instead of 9x^2. Finally, the product rule cannot be used on different bases, so x^2 x y^3 cannot be simplified further.
