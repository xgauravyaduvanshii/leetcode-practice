// LeetCode 3453. Separate Squares I — Medium
// https://leetcode.com/problems/separate-squares-i/
// Submission 2207405698 — Accepted, Java
//
// My thinking: same idea as the Python version — the area below a
// horizontal line at height y grows monotonically with y, each square
// contributing l * clamp(y - y_i, 0, l_i), so the line that splits the
// total area in half is a binary-search target. The total area is the
// sum of l_i^2, and I search for the y where the area below it equals
// half of that total. Sixty iterations shrink a 2e9-wide interval far
// below the 1e-5 tolerance the problem allows, and the returned y is
// the smallest one achieving the split, since the area below is
// continuous and strictly increasing wherever any square is cut.
class Solution {
    public double separateSquares(int[][] squares) {
        double total = 0;
        for (int[] sq : squares) {
            double l = sq[2];
            total += l * l;
        }
        double half = total / 2.0;
        double lo = 0.0, hi = 2e9;
        for (int it = 0; it < 60; it++) {
            double mid = (lo + hi) / 2.0;
            double below = 0;
            for (int[] sq : squares) {
                double y = sq[1];
                double l = sq[2];
                if (mid > y) {
                    below += l * Math.min(mid - y, l);
                }
            }
            if (below < half) {
                lo = mid;
            } else {
                hi = mid;
            }
        }
        return (lo + hi) / 2.0;
    }
}
