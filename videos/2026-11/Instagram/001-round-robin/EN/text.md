# The round-robin identity

Draw the players. An arrow points from the winner to the loser. A beats the other three. B beats C, C beats D, and D beats B. Every pair plays exactly once. No draws.

Represent each score as a square. The wins give nine tiles and three little tiles. The losses give three squares of four tiles. Twelve in both cases. This is no coincidence.

In any tournament with n players, each plays exactly n minus one games. Wins and losses therefore share a constant total length. If one increases, the other decreases by the same amount.

Take two squares of side lengths three and two. Remove the small one from the large one. The five remaining tiles rearrange into a rectangle. In general, its sides are the difference and the sum of the two lengths. If losses dominate, count the area negatively.

The sum of the lengths is always n minus one. Add the signed area differences for all players. The common factor comes outside the sum. Our problem about squares becomes a counting problem.

A tournament matrix lets us see wins and losses at once. Each blue cell in the winner's row and the loser's column represents one game. Rows count wins and columns count losses. We count exactly the same cells in two ways, so the totals agree.

A local constraint. A global count. And a surprising identity becomes inevitable. Next time you encounter a sum of squares, ask what those squares are counting. That is the beauty of this problem from the nineteen sixty-five Putnam competition.