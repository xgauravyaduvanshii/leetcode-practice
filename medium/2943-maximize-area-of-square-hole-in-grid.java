// LeetCode 2943. Maximize Area of Square Hole in Grid — Medium
// https://leetcode.com/problems/maximize-area-of-square-hole-in-grid/
// Submission 2206049034 — Accepted, Java
//
// My thinking: same idea as the Python version — the longest run
// of consecutive bars in each direction, plus one, gives the gap
// size; the biggest square is limited by the smaller side,
// squared.
class Solution {
    public int maximizeSquareHoleArea(int n, int m, int[] hBars, int[] vBars) {
        int side = Math.min(longestRun(hBars) + 1, longestRun(vBars) + 1);
        return side * side;
    }

    private int longestRun(int[] bars) {
        Arrays.sort(bars);
        int best = 1, cur = 1;
        for (int i = 1; i < bars.length; i++) {
            if (bars[i] == bars[i - 1] + 1) cur++;
            else cur = 1;
            best = Math.max(best, cur);
        }
        return best;
    }
}
