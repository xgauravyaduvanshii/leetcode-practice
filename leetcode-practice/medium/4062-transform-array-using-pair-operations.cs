// LeetCode 4062. Transform Array Using Pair Operations — Medium
// https://leetcode.com/problems/transform-array-using-pair-operations/
// Submission 2209427033 — Accepted, C#
//
// My thinking: same idea as the Python version — one operation keeps
// the pair's sum (and therefore the whole array's sum) unchanged,
// and a pair's sum can be split between its two positions in any
// way, so any distribution of the same total is reachable. Source
// can become target exactly when the two sums are equal.
public class Solution {
    public bool CanTransform(int[] source, int[] target) {
        long s = 0, t = 0;
        foreach (int x in source) s += x;
        foreach (int x in target) t += x;
        return s == t;
    }
}
