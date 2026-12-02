# Why this polynomial can never be negative

Let f of x be a polynomial with real coefficients, and suppose that f of x plus f prime of x is strictly positive for all real numbers x. Prove that f of x is strictly positive for all real numbers x.

Let's picture the height and slope of a curve. Could it cross below the horizontal axis despite our hypothesis? We will examine that possibility and uncover a contradiction.

If f is constant, its derivative is zero and the result is immediate. Otherwise, its derivative has lower degree. So f and f plus f prime share the leading term. Since the latter is positive everywhere, its degree is even and its leading coefficient positive. Both ends of f therefore tend to positive infinity.

First imagine that the curve touches the horizontal axis at a multiple root. Both height and slope are zero. Their sum is zero, contradicting strict positivity. Any real root must therefore be simple.

Now suppose there are real roots. Both ends are positive and every root is simple, so there are an even number of roots. Between the first two roots, the curve changes sign and becomes negative. We will use this valley against our assumption.

At both roots the height is the same: zero. Rolle's theorem guarantees a point between them where the slope is zero. A horizontal tangent appears in the valley. But the height of this point is strictly negative.

At this point, height plus slope is simply the negative height. Impossible, because the sum was required to be positive everywhere. There are no real roots. Since the polynomial is positive at the ends, continuity prevents it from becoming negative or zero.

There is even a shortcut. Since f tends to positive infinity at both ends, it attains a global minimum at some m. At that point its derivative is zero. The assumption gives f of m strictly positive. Every value of f is at least this minimum. Here is a second proof, without counting roots.

Take the family x squared plus c. Adding its derivative gives x plus one squared, plus c minus one. The condition is precisely c greater than one. As we move the two parabolas upward, we see that when the second is strictly positive everywhere, so is the first. This is an example; our proof works for every real polynomial.

A simple condition on height and slope imposes a global property on the entire curve. That is the beauty of Rolle's theorem and the minimum. One problem, two proofs, one geometric idea.