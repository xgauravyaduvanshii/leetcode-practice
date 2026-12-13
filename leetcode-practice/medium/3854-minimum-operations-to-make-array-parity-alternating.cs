// LeetCode 3854. Minimum Operations to Make Array Parity Alternating — Medium
// https://leetcode.com/problems/minimum-operations-to-make-array-parity-alternating/
// Submission 2208741063 — Accepted, C# (1031/1031)
//
// My thinking: there are only two parity patterns — even indices
// even and odd indices odd, or the other way round. In a pattern, a
// position whose parity is already right stays fixed, because moving
// it would only add operations; a position with the wrong parity
// must move by an odd amount, so exactly once, by +1 or -1, in a
// minimum-operations solution. So the operation count of a pattern
// is just its number of wrong-parity positions, and the only freedom
// is which way each wrong position moves. The fixed positions span
// [lo, hi]; each wrong position should move towards that span — if
// one of its two moves lands inside the span it costs nothing, if
// the value sits below the span move up, if above move down — since
// any move away from the span can only widen the final range. The
// one exception is when every fixed value is the same number F and
// a wrong position also holds F: its two moves, F - 1 and F + 1,
// are not decided independently, because whether going down is free
// depends on how far the other moves already pull the range. Those
// tied positions are decided jointly by comparing all-down, all-up,
// and (with two or more of them) mixed. (If
// a pattern has no correct-parity position at all, there is no fixed
// span to aim at, so I skip it: the other pattern then has at least
// one correct position and strictly fewer operations.) I take the
// pattern with fewer operations, breaking ties by the smaller range.
using System.Collections.Generic;
using System.Linq;

public class Solution {
    public int[] MakeParityAlternating(int[] nums) {
        int? bestOps = null;
        int bestSpan = 0;
        for (int p = 0; p < 2; p++) {
            bool startEven = p == 0;
            var fixed = new List<int>();
            var wrong = new List<int>();
            for (int i = 0; i < nums.Length; i++) {
                bool wantEven = (i % 2 == 0) == startEven;
                if ((nums[i] % 2 == 0) == wantEven) fixed.Add(nums[i]);
                else wrong.Add(nums[i]);
            }
            if (fixed.Count == 0) continue;
            int lo = fixed.Min();
            int hi = fixed.Max();
            int span;
            if (lo == hi) {
                // Every fixed value equals lo. A wrong value below lo
                // must move up and one above lo must move down, but a
                // wrong value equal to lo can go either way, and that
                // choice is not independent: if another move already
                // pulls the minimum down, going down here is free,
                // and likewise on the top. So the forced moves are
                // decided first, then the best of all-down, all-up,
                // or mixed (mixed needs at least two tied positions).
                int tied = 0;
                int newLo = lo;
                int newHi = hi;
                foreach (int v in wrong) {
                    if (v == lo) tied++;
                    else if (v < lo) newLo = Math.Min(newLo, v + 1);
                    else newHi = Math.Max(newHi, v - 1);
                }
                if (tied == 0) {
                    span = newHi - newLo;
                } else {
                    span = newHi - Math.Min(newLo, lo - 1);
                    span = Math.Min(span, Math.Max(newHi, lo + 1) - newLo);
                    if (tied >= 2)
                        span = Math.Min(span, Math.Max(newHi, lo + 1) - Math.Min(newLo, lo - 1));
                }
            } else {
                int newLo = lo;
                int newHi = hi;
                foreach (int v in wrong) {
                    int choice;
                    if (v - 1 >= lo && v - 1 <= hi) choice = v - 1;
                    else if (v + 1 >= lo && v + 1 <= hi) choice = v + 1;
                    else if (v < lo) choice = v + 1;
                    else if (v > hi) choice = v - 1;
                    else choice = v + 1; // unreachable when lo < hi
                    if (choice < newLo) newLo = choice;
                    if (choice > newHi) newHi = choice;
                }
                span = newHi - newLo;
            }
            int ops = wrong.Count;
            if (bestOps == null || ops < bestOps || (ops == bestOps && span < bestSpan)) {
                bestOps = ops;
                bestSpan = span;
            }
        }
        return new int[] { bestOps.Value, bestSpan };
    }
}
