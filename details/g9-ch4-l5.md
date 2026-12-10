# Geometric Sequences

A ball dropped from a height bounces back to a fraction of that height, then to a fraction of that, and so on. A sheet of paper folded again and again doubles its thickness at each fold. Lists of numbers like these, where each term is a fixed multiple of the one before, are called geometric sequences. They are the discrete form of exponential functions, and they are used to model growth, decay and repeated percent changes.

## Key ideas

A geometric sequence is a list of numbers in which each term is found by multiplying the previous term by the same number, called the common ratio, r. The sequence 3, 6, 12, 24, ... has r = 2, and the sequence 81, 27, 9, 3, ... has r = 1/3. To find the ratio, divide any term by the term before it. A ratio greater than 1 makes the terms grow, a ratio between 0 and 1 makes them shrink, and a negative ratio makes the signs alternate between positive and negative.

There are two ways to describe the terms. The recursive formula says how to get the next term from the previous one: a(n) = a(n-1) x r. It is easy to understand, but to find the 50th term you would have to calculate the 49 terms before it. The explicit formula gives any term directly: a(n) = a1 x r^(n-1), where a1 is the first term and n is the position of the term. The exponent is n - 1, and not n, because the first term has not been multiplied by r yet. To get to the second term we multiply once, to get to the third twice, and so on. The explicit formula is an exponential function of n, with the domain limited to the whole numbers 1, 2, 3, and so on.

It is useful to compare this with an arithmetic sequence, which adds a common difference and gives a linear function. To tell the two apart, check the differences first. If they are constant, the sequence is arithmetic. If not, check the ratios, and if they are constant, the sequence is geometric. For 2, 4, 8, the differences are 2 and 4, which are not constant, but the ratios are both 2, so it is geometric. Checking a single ratio is not enough, since the ratio must be the same for every pair of neighbors.

<!--fx-->
## Key formulas
Geometric sequence:
\[ a_n=a_1\cdot r^{\,n-1} \]

## Worked examples

**Example 1: Find the 7th term of 2, 6, 18, 54, ...**
1. Find the ratio: r = 6 / 2 = 3, and the first term is a1 = 2.
2. Use the explicit formula: a(7) = 2 x 3^(7-1) = 2 x 3^6 = 2 x 729.
3. The 7th term is 1,458.

**Example 2: A geometric sequence has a1 = 5 and r = -2. Write the first four terms.**
1. The first term is 5.
2. Multiply by -2: 5 x (-2) = -10. Again: -10 x (-2) = 20.
3. Again: 20 x (-2) = -40. The terms are 5, -10, 20, -40, and the signs alternate because the ratio is negative.

**Example 3: Which term of 4, 8, 16, ... equals 256?**
1. The ratio is 2 and the first term is 4, so a(n) = 4 x 2^(n-1) = 256.
2. Divide both sides by 4: 2^(n-1) = 64, and 64 = 2^6.
3. So n - 1 = 6, which gives n = 7. Check: the terms are 4, 8, 16, 32, 64, 128, 256, so 256 is the 7th term.

## Common mistakes

A common error is to use r^n instead of r^(n-1) in the explicit formula, which gives the next term. Another is to multiply a1 by r before applying the exponent, so that 3 x 2^4 = 48 is mistaken for 6^4. The exponent applies only to r. Students also call a sequence geometric after checking only one ratio, but all the ratios must be equal. Finally, do not forget that r can be negative or a fraction, and both are allowed.
