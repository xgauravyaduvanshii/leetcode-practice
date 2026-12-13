// LeetCode 3239. Minimum Number of Flips to Make Binary Grid Palindromic I — Medium
// https://leetcode.com/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-i/
// Submission 2206945624 — Accepted, Java
//
// My thinking: same idea as the Python version — count the flips
// that make all rows palindromic and the flips that make all
// columns palindromic separately, then take the cheaper total.

class Solution {
    public int minFlips(int[][] grid) {
        int m = grid.length, n = grid[0].length;
        int rows = 0;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n / 2; j++) {
                if (grid[i][j] != grid[i][n - 1 - j]) rows++;
            }
        }
        int cols = 0;
        for (int j = 0; j < n; j++) {
            for (int i = 0; i < m / 2; i++) {
                if (grid[i][j] != grid[m - 1 - i][j]) cols++;
            }
        }
        return Math.min(rows, cols);
    }
}
