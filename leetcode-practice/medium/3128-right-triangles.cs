// LeetCode 3128. Right Triangles — Medium
// https://leetcode.com/problems/right-triangles/
// Submission 2206713349 — Accepted, C#
//
// My thinking: same idea as the Python version — at a 1-cell the
// right angle can pair any other 1 in its row with any other 1
// in its column, so count the ones per row and per column once
// and add (row - 1) * (col - 1) for every 1-cell.

public class Solution {
    public long NumberOfRightTriangles(int[][] grid) {
        int m = grid.Length;
        int n = grid[0].Length;
        int[] rows = new int[m];
        int[] cols = new int[n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                rows[i] += grid[i][j];
                cols[j] += grid[i][j];
            }
        }
        long ans = 0;
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                if (grid[i][j] == 1) {
                    ans += (long)(rows[i] - 1) * (cols[j] - 1);
                }
            }
        }
        return ans;
    }
}
