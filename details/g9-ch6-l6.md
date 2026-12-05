# Comparing Linear, Quadratic and Exponential Models

The course has introduced three families of functions, and each describes a different way in which a quantity can change. Choosing the right model for a set of data is a central skill of applied mathematics, because the wrong choice leads to predictions that are wildly off. The good news is that the families can be told apart from a table of values by a simple test, without drawing a graph.

## Key ideas

To use the tests, the x-values in the table must be equally spaced. For a linear function, y = mx + b, the first differences, which are the changes in y from one row to the next, are constant. The constant is the slope times the spacing. The function adds the same amount at every step.

For a quadratic function, y = ax^2 + bx + c, the first differences are not constant, but the second differences, which are the differences of the first differences, are constant. The rate of change itself changes at a steady pace, and this is what makes the graph curve.

For an exponential function, y = a x b^x, neither kind of difference is constant, but the ratios of consecutive y-values are. The function multiplies by the same factor at every step. It is important to apply the tests in a sensible order: check the first differences, then the second differences, and then the ratios. The first differences alone cannot separate a quadratic function from an exponential one, since both have first differences that change.

The long-run behavior is different for each. A linear function grows by a fixed amount. A quadratic function grows faster and faster, but at a steady rate of acceleration. An exponential function with b greater than 1 eventually outgrows every linear and quadratic function, no matter how large their coefficients are. A comparison of y = 2^x and y = x^2 shows this. They are equal at x = 2 and x = 4, with values 4 and 16. At x = 3, 2^3 = 8 is less than 3^2 = 9. After x = 4, the exponential is always larger, with 32 against 25 at x = 5, and 1024 against 100 at x = 10. So an exponential may start below a quadratic, but it passes it later.

The context also helps in choosing a model. Constant weekly savings are linear, the area of a square as its side grows is quadratic, and a population that doubles each year, or a loan with compound interest, is exponential.

## Worked examples

**Example 1: Identify the model for x = 0, 1, 2, 3 and y = 2, 5, 8, 11.**
1. Compute the first differences: 5 - 2 = 3, 8 - 5 = 3, 11 - 8 = 3.
2. The differences are constant, so the model is linear.
3. The slope is 3 and the y-intercept is 2, so y = 3x + 2.

**Example 2: Identify the model for x = 0, 1, 2, 3 and y = 1, 2, 5, 10.**
1. The first differences are 1, 3, 5, which are not constant.
2. The second differences are 3 - 1 = 2 and 5 - 3 = 2, which are constant.
3. The model is quadratic. The constant y-intercept is 1, and y = x^2 + 1 fits all four values.

**Example 3: Identify the model for x = 0, 1, 2, 3 and y = 3, 6, 12, 24.**
1. The first differences are 3, 6, 12, which are not constant, and the second differences, 3 and 6, are not constant either.
2. The ratios are 6 / 3 = 2, 12 / 6 = 2, 24 / 12 = 2, and they are constant.
3. The model is exponential, with y = 3 x 2^x.

## Common mistakes

A frequent mistake is to rely on the first differences alone, which cannot distinguish a quadratic from an exponential function. Another is to compare differences when the x-values are not equally spaced, which makes the tests invalid. Students also think that an exponential function must always be above a quadratic, but it can start below and pass it later. Finally, remember that the context matters, and a model that fits a few points may fail to predict far away.
