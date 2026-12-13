// LeetCode 3619. Count Islands With Total Value Divisible by K — Medium
// https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k/
// Submission 2207978497 — Accepted, Java (670/670)
//
// My thinking: same idea as the Python version — an island is a
// 4-directionally connected group of positive cells, so I scan
// the grid and flood-fill every unvisited positive cell with an
// explicit stack, zeroing each cell as I visit it so it is never
// counted twice. I add each cell's value into the island's total
// as I go (a long, since cell values reach 1e6), then count the
// island when total % k == 0. The stack avoids recursion depth
// limits on the up-to-1e5-cell grid.
class Solution {
    public int countIslands(int[][] grid, int k) {
        int m = grid.length, n = grid[0].length;
        int ans = 0;
        int[] dr = {1, -1, 0, 0};
        int[] dc = {0, 0, 1, -1};
        java.util.ArrayDeque<int[]> stack = new java.util.ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] <= 0) continue;
                long total = grid[r][c];
                grid[r][c] = 0;
                stack.push(new int[]{r, c});
                while (!stack.isEmpty()) {
                    int[] cell = stack.pop();
                    for (int d = 0; d < 4; d++) {
                        int nr = cell[0] + dr[d], nc = cell[1] + dc[d];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] > 0) {
                            total += grid[nr][nc];
                            grid[nr][nc] = 0;
                            stack.push(new int[]{nr, nc});
                        }
                    }
                }
                if (total % k == 0) ans++;
            }
        }
        return ans;
    }
}
