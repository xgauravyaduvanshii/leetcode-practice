// LeetCode 3752. Lexicographically Smallest Negated Permutation that Sums to Target — Medium
// https://leetcode.com/problems/lexicographically-smallest-negated-permutation-that-sums-to-target/
// Submission 2208401357 — Accepted, C# (831/831)
//
// My thinking: flipping the sign of a value x changes the sum
// by -2x, so to reach the target I must pick a subset of
// 1..n whose values add up to (total - target) / 2, which
// needs that difference to be non-negative and even. I take
// the largest values first, because flipping a big value
// early keeps the small positions positive and the result
// lexicographically smallest, then I negate exactly the
// chosen values and sort.
public class Solution {
    public int[] LexSmallestNegatedPerm(int n, long target) {
        long total = (long)n * (n + 1) / 2;
        long diff = total - target;
        if (diff < 0 || diff % 2 != 0) {
            return new int[0];
        }
        long need = diff / 2;
        bool[] flipped = new bool[n + 1];
        for (int x = n; x >= 1; x--) {
            if (x <= need) {
                flipped[x] = true;
                need -= x;
                if (need == 0) {
                    break;
                }
            }
        }
        if (need != 0) {
            return new int[0];
        }
        int[] result = new int[n];
        for (int i = 1; i <= n; i++) {
            result[i - 1] = flipped[i] ? -i : i;
        }
        Array.Sort(result);
        return result;
    }
}
