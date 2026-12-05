# Functions and Function Notation

A vending machine is a good picture of a function. You press one button, and you get one particular item. The same button never gives two different items on different days. In mathematics, a function is a rule that links each input to exactly one output. The idea is everywhere, from the cost of a taxi ride, which depends on the distance, to the height of a ball, which depends on the time. Function notation gives us a clear and compact way to talk about these rules.

## Key ideas

A function assigns to each input exactly one output. The set of all possible inputs is the domain, and the set of all resulting outputs is the range. For the pairs {(1, 2), (3, 4), (5, 6)}, the domain is {1, 3, 5} and the range is {2, 4, 6}. This is a function, because each input appears only once. The pairs {(1, 2), (1, 3), (2, 4)} are not a function, since the input 1 leads to two different outputs, 2 and 3. It is important to notice that different inputs are allowed to share the same output. The pairs {(1, 2), (2, 2), (3, 2)} are still a function, because no single input has two outputs.

On a graph, the vertical line test checks this property. If every vertical line crosses the graph at most once, then each x-value has at most one y-value, and the graph is a function. A circle fails the test, since a vertical line through it meets the circle twice.

Function notation writes the output as f(x), read as f of x. It does not mean f times x. It means the value of f when the input is x. If f(x) = 2x + 1, then f(3) is found by replacing x with 3: f(3) = 2(3) + 1 = 7. When the input is negative, use parentheses. For g(x) = x^2 - 4, we have g(-3) = (-3)^2 - 4 = 9 - 4 = 5. We can also be given the output and asked for the input. If f(x) = 3x - 2 and f(a) = 10, then 3a - 2 = 10, so 3a = 12 and a = 4.

A composition of functions uses the output of one function as the input of another. The notation f(g(x)) means that we use g first, and then put its result into f. The order is from the inside out, which is the same as the order of operations with parentheses.

## Worked examples

**Example 1: Decide whether each set of pairs is a function.**
1. For {(1, 2), (3, 4), (5, 6)}, the inputs 1, 3 and 5 each appear once, so this is a function with domain {1, 3, 5} and range {2, 4, 6}.
2. For {(1, 2), (1, 3), (2, 4)}, the input 1 has two outputs, so this is not a function.
3. For {(1, 2), (2, 2), (3, 2)}, every input has one output, even though the outputs are equal, so this is a function.

**Example 2: Evaluate with function notation.** Let f(x) = 2x + 1 and g(x) = x^2 - 4.
1. Find f(3): substitute x = 3 to get 2(3) + 1 = 6 + 1 = 7.
2. Find g(-3): substitute with parentheses: (-3)^2 - 4 = 9 - 4 = 5.
3. Find the input for which f(x) = 15: solve 2x + 1 = 15, so 2x = 14 and x = 7.

**Example 3: Compose the functions.** Let f(x) = 2x - 1 and g(x) = x + 4. Find f(g(1)).
1. Work on the inside first: g(1) = 1 + 4 = 5.
2. Put that result into f: f(5) = 2(5) - 1.
3. Calculate: f(g(1)) = 10 - 1 = 9.

## Common mistakes

A very common mistake is to read f(3) as f times 3. The notation means the value of the function when x = 3, so we replace x by 3 in the rule. Another is to forget the parentheses when the input is negative, which gives -3^2 - 4 = -13 instead of 5. The third mistake is to do the outside function first in a composition. In f(g(1)), the function g works first, because it is closest to the input.
