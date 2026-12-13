// LeetCode 3195. Find the Minimum Area to Cover All Ones I — Medium
// https://leetcode.com/problems/find-the-minimum-area-to-cover-all-ones-i/
// Submission 2206762481 — Accepted, Java
//
// My thinking: same idea as the Python version — the covering
// rectangle is fixed by the topmost, bottommost, leftmost and
// rightmost 1; one scan finds the four bounds.

class Solution {
    public int minimumArea(int[][] grid) {
        int minRow = grid.length, maxRow = -1;
        int minCol = grid[0].length, maxCol = -1;
        for (int i = 0; i < grid.length; i++) {
            for (int j = 0; j < grid[0].length; j++) {
                if (grid[i][j] == 1) {
                    minRow = Math.min(minRow, i);
                    maxRow = Math.max(maxRow, i);
                    minCol = Math.min(minCol, j);
                    maxCol = Math.max(maxCol, j);
                }
            }
        }
        return (maxRow - minRow + 1) * (maxCol - minCol + 1);
    }
}
