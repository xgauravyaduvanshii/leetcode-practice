// LeetCode 3446. Sort Matrix by Diagonals — Medium
// https://leetcode.com/problems/sort-matrix-by-diagonals/
// Submission 2207392957 — Accepted, C#

// My thinking: same idea as the Python version — a diagonal is fixed
// by i - j, and each diagonal is independent of the others, so handle
// them one at a time: collect its values, sort them, write them back
// down the same diagonal. Diagonals in the bottom-left triangle,
// including the main diagonal, start at (r, 0) and are sorted in
// non-increasing order; diagonals in the top-right triangle start at
// (0, c) for c >= 1 and are sorted in non-decreasing order.
public class Solution {
    public int[][] SortMatrix(int[][] grid) {
        int n = grid.Length;
        // Bottom-left triangle, main diagonal included: descending.
        for (int r = 0; r < n; r++) {
            var vals = new List<int>();
            int i = r, j = 0;
            while (i < n && j < n) {
                vals.Add(grid[i][j]);
                i++;
                j++;
            }
            vals.Sort((a, b) => b.CompareTo(a));
            i = r;
            j = 0;
            foreach (int v in vals) {
                grid[i][j] = v;
                i++;
                j++;
            }
        }
        // Top-right triangle: ascending.
        for (int c = 1; c < n; c++) {
            var vals = new List<int>();
            int i = 0, j = c;
            while (i < n && j < n) {
                vals.Add(grid[i][j]);
                i++;
                j++;
            }
            vals.Sort();
            i = 0;
            j = c;
            foreach (int v in vals) {
                grid[i][j] = v;
                i++;
                j++;
            }
        }
        return grid;
    }
}
