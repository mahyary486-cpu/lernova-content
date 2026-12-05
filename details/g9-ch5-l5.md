# Factoring Special Cases and by Grouping

Some polynomials follow patterns that make factoring much faster than the general method. These patterns are the special products of the earlier lesson, run backwards. If you can recognize them, you can factor in one step what would otherwise need a search for numbers. Factoring by grouping extends the idea to polynomials with four terms.

## Key ideas

The first pattern is the difference of squares: a^2 - b^2 = (a + b)(a - b). Any expression made of two perfect squares separated by a minus sign can be factored in this way. For 25x^2 - 49, notice that 25x^2 = (5x)^2 and 49 = 7^2, so the factors are (5x + 7)(5x - 7). The sum of squares, such as x^2 + 9, cannot be factored over the real numbers, because no choice of signs makes the middle terms cancel.

The second pattern is the perfect square trinomial: a^2 + 2ab + b^2 = (a + b)^2 and a^2 - 2ab + b^2 = (a - b)^2. A trinomial fits this pattern if its first and last terms are perfect squares, and the middle term is twice the product of their square roots. For 4x^2 + 20x + 25, the square roots of the end terms are 2x and 5, and twice their product is 2(2x)(5) = 20x, which matches the middle term, so the trinomial equals (2x + 5)^2. It is important to check the middle term, because x^2 + 10x + 16, for example, has a square at the start, but the last term is not a perfect square.

The third method is factoring by grouping, used when there are four terms. Split the polynomial into two pairs, take out the common factor from each pair, and look for the same binomial in both results. If it appears, factor it out. In x^3 + 3x^2 + 2x + 6, the first pair gives x^2(x + 3), and the second pair gives 2(x + 3), and the common binomial is x + 3. If the third term is negative, take out a negative factor so that the binomials match.

In every problem, take out the GCF first. It often reveals a hidden pattern. For 2x^3 - 50x, the GCF is 2x, which leaves x^2 - 25, a difference of squares. The complete factorization is 2x(x + 5)(x - 5).

## Worked examples

**Example 1: Factor 25x^2 - 49.**
1. Write each term as a perfect square: (5x)^2 - 7^2, and notice the minus sign between them.
2. Apply the difference of squares pattern with a = 5x and b = 7.
3. The factors are (5x + 7)(5x - 7). Check: 25x^2 - 35x + 35x - 49 = 25x^2 - 49.

**Example 2: Factor x^2 - 10x + 25.**
1. The first term x^2 is the square of x, and the last term 25 is the square of 5.
2. The middle term should be 2(x)(5) = 10x, and it matches, with the minus sign.
3. The trinomial is a perfect square: (x - 5)^2.

**Example 3: Factor x^3 + 3x^2 + 2x + 6 by grouping.**
1. Group the terms in pairs: (x^3 + 3x^2) + (2x + 6).
2. Factor each pair: x^2(x + 3) + 2(x + 3).
3. Both pairs contain the binomial x + 3, so factor it out: (x + 3)(x^2 + 2).

## Common mistakes

A common mistake is to try to factor a sum of squares, such as x^2 + 16. It cannot be factored over the real numbers. Another is to call x^2 + 10x + 25 a perfect square without checking the middle term, which here happens to match, but in other cases may not. Students also forget to take out the GCF first, which hides the pattern. Finally, when grouping, a sign slip often occurs if the third term is negative. For x^3 - 2x^2 - 3x + 6, factor out a negative from the second pair, giving x^2(x - 2) - 3(x - 2), so that the binomials match.
