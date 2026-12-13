// LeetCode 2865. Beautiful Towers I — Medium
// https://leetcode.com/problems/beautiful-towers-i/
// Submission 2205454183 — Accepted, C#
//
// My thinking: same idea as the Python version — pick the peak
// tower, then heights can only stay the same or fall as I move
// away from it on either side. For a peak at i each side adds a
// running minimum starting from heights[i]. I try every position
// as the peak and keep the largest total.
public class Solution {
    public long MaximumSumOfHeights(int[] heights) {
        int n = heights.Length;
        long best = 0;
        for (int i = 0; i < n; i++) {
            long total = heights[i];
            int cur = heights[i];
            for (int j = i - 1; j >= 0; j--) {
                cur = Math.Min(cur, heights[j]);
                total += cur;
            }
            cur = heights[i];
            for (int j = i + 1; j < n; j++) {
                cur = Math.Min(cur, heights[j]);
                total += cur;
            }
            best = Math.Max(best, total);
        }
        return best;
    }
}
