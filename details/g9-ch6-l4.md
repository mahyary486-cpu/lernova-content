# The Quadratic Formula and Discriminant

Factoring is fast when it works, and completing the square always works but takes several steps. The quadratic formula combines the best of both. It is what you obtain when completing the square is carried out once and for all on the general equation ax^2 + bx + c = 0, and it gives the solutions of any quadratic equation by substituting three numbers. Together with the discriminant, which tells you the type of solutions before you start, it is the most powerful tool of the chapter.

## Key ideas

For a quadratic equation ax^2 + bx + c = 0, the solutions are given by x = (-b plus or minus sqrt(b^2 - 4ac)) / (2a). Before using it, write the equation with all terms on one side, equal to zero, and identify a, b and c, with their signs. For x^2 - 5x + 6 = 0, we have a = 1, b = -5 and c = 6. The sign of b matters. When b is negative, -b is positive. The whole numerator is divided by 2a, and not only the square root.

The expression under the square root, D = b^2 - 4ac, is the discriminant, and it tells how many real solutions the equation has. If D is positive, the square root is a real number, and the plus and minus signs give two different real solutions, which means that the parabola crosses the x-axis twice. If D is zero, the plus and minus give the same number, so there is exactly one solution, and the vertex touches the x-axis. If D is negative, the square root is not a real number, so there are no real solutions, and the parabola misses the x-axis. When D is a perfect square, the solutions are rational numbers, which means that the quadratic could also have been solved by factoring.

The discriminant is also useful for finding unknown coefficients. To find the value of k for which x^2 + 6x + k = 0 has exactly one solution, set D = 0, which gives 36 - 4k = 0, so k = 9.

To choose a method, factor if the factors are easy to see, use square roots when there is no x term, and use the formula when nothing else is quick. The formula works every time, and so it is a safe choice.

<!--fx-->
## Figure
[[fig:us-discriminant~Three parabolas that all open upward. One crosses the x-axis twice (discriminant D greater than 0, two real roots), one touches the x-axis once (D = 0, one root) and one stays above the axis (D less than 0, no real roots).]]

## Key formulas
Quadratic formula:
\[ x=\frac{-b\pm\sqrt{b^2-4ac}}{2a} \]
Discriminant:
\[ D=b^2-4ac \]

## Worked examples

**Example 1: Solve x^2 - 5x + 6 = 0.**
1. Identify a = 1, b = -5 and c = 6.
2. Calculate the discriminant: D = (-5)^2 - 4(1)(6) = 25 - 24 = 1.
3. Substitute: x = (5 plus or minus 1) / 2, so x = 6/2 = 3 or x = 4/2 = 2.

**Example 2: Solve 2x^2 + 3x - 4 = 0.**
1. Identify a = 2, b = 3 and c = -4.
2. Calculate D = 3^2 - 4(2)(-4) = 9 + 32 = 41, which is positive but not a perfect square.
3. Then x = (-3 plus or minus sqrt(41)) / 4, which is approximately 0.85 and -2.35.

**Example 3: How many real solutions does x^2 + 4x + 7 = 0 have?**
1. Identify a = 1, b = 4 and c = 7.
2. Calculate D = 16 - 4(1)(7) = 16 - 28 = -12.
3. The discriminant is negative, so there are no real solutions, and the graph never touches the x-axis.

## Common mistakes

A common mistake is to forget that -b is positive when b is negative. Another is to write the formula incorrectly, such as sqrt(b^2) - 4ac, or to divide only part of the numerator by 2a. Students also make sign errors when c is negative. Then -4ac becomes positive, as in Example 2. Finally, the formula can only be used after all the terms have been moved to one side, so that the equation reads ax^2 + bx + c = 0. Using it before that gives a wrong value of c.
