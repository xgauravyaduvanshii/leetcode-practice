// LeetCode 3546. Equal Sum Grid Partition I — Medium
// https://leetcode.com/problems/equal-sum-grid-partition-i/
// Submission 2207703356 — Accepted, Java (686/686)
//
// My thinking: same idea as the Python version — the two sections
// must each hold half the total, so the total has to be even and
// the cut has to sit where a running sum first reaches exactly
// half of it. I scan the row sums from the top, stopping before
// the last row so both sections stay non-empty, and then do the
// same down the column sums from the left. Either scan hitting
// the target means a valid cut exists.
class Solution {
    public boolean canPartitionGrid(int[][] grid) {
        long total = 0;
        for (int[] row : grid) {
            for (int v : row) {
                total += v;
            }
        }
        if (total % 2 != 0) {
            return false;
        }
        long target = total / 2;
        long running = 0;
        for (int i = 0; i < grid.length - 1; i++) {
            for (int v : grid[i]) {
                running += v;
            }
            if (running == target) {
                return true;
            }
        }
        int n = grid[0].length;
        long[] cols = new long[n];
        for (int[] row : grid) {
            for (int j = 0; j < n; j++) {
                cols[j] += row[j];
            }
        }
        running = 0;
        for (int j = 0; j < n - 1; j++) {
            running += cols[j];
            if (running == target) {
                return true;
            }
        }
        return false;
    }
}
