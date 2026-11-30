// LeetCode 3047. Find the Largest Area of Square Inside Two Rectangles — Medium
// https://leetcode.com/problems/find-the-largest-area-of-square-inside-two-rectangles/
// Submission 2206401177 — Accepted, C#
//
// My thinking: same idea as the Python version — try every pair of
// rectangles, measure their overlap, and keep the largest square
// that fits inside it, with side equal to the smaller overlap side.
public class Solution {
    public int LargestSquareArea(int[][] bottomLeft, int[][] topRight) {
        int n = bottomLeft.Length;
        int best = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                int w = Math.Min(topRight[i][0], topRight[j][0]) - Math.Max(bottomLeft[i][0], bottomLeft[j][0]);
                int h = Math.Min(topRight[i][1], topRight[j][1]) - Math.Max(bottomLeft[i][1], bottomLeft[j][1]);
                if (w > 0 && h > 0) {
                    int side = Math.Min(w, h);
                    best = Math.Max(best, side * side);
                }
            }
        }
        return best;
    }
}
