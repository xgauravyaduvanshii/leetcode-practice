// LeetCode 3567. Minimum Absolute Difference in Sliding Submatrix — Medium
// https://leetcode.com/problems/minimum-absolute-difference-in-sliding-submatrix/
// Submission 2207819468 — Accepted, Java (723/723)
//
// My thinking: same idea as the Python version — a k x k window
// holds at most 900 values and there are at most 900 windows, so
// I look at each window directly. The smallest difference between
// two distinct values is always between neighbours once the
// distinct values are sorted, so I collect them in a TreeSet
// (sorted, deduplicated) and scan adjacent pairs; a window with
// fewer than two distinct values scores 0.
class Solution {
    public int[][] minAbsDiff(int[][] grid, int k) {
        int m = grid.length;
        int n = grid[0].length;
        int[][] ans = new int[m - k + 1][n - k + 1];
        for (int i = 0; i <= m - k; i++) {
            for (int j = 0; j <= n - k; j++) {
                java.util.TreeSet<Integer> values = new java.util.TreeSet<>();
                for (int r = i; r < i + k; r++) {
                    for (int c = j; c < j + k; c++) {
                        values.add(grid[r][c]);
                    }
                }
                int best = 0;
                Integer prev = null;
                for (int v : values) {
                    if (prev != null) {
                        int diff = v - prev;
                        if (best == 0 || diff < best) {
                            best = diff;
                        }
                    }
                    prev = v;
                }
                ans[i][j] = best;
            }
        }
        return ans;
    }
}
