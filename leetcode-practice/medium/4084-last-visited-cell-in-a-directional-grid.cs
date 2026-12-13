// LeetCode 4084. Last Visited Cell in a Directional Grid — Medium
// https://leetcode.com/problems/last-visited-cell-in-a-directional-grid/
// Submission 2209460300 — Accepted, C#
//
// My thinking: same idea as the Python version — just walk: from the
// current cell follow its direction; stop when the next cell is
// outside the grid or already visited, and return the cell I am
// standing on. The visited set guarantees the walk ends.
public class Solution {
    public int[] LastVisitedCell(char[][] grid) {
        int m = grid.Length, n = grid[0].Length;
        bool[][] seen = new bool[m][];
        for (int i = 0; i < m; i++) seen[i] = new bool[n];
        int r = 0, c = 0;
        seen[0][0] = true;
        while (true) {
            int dr = 0, dc = 0;
            if (grid[r][c] == 'L') dc = -1;
            else if (grid[r][c] == 'R') dc = 1;
            else if (grid[r][c] == 'U') dr = -1;
            else dr = 1;
            int nr = r + dr, nc = c + dc;
            if (nr < 0 || nr >= m || nc < 0 || nc >= n || seen[nr][nc]) {
                return new int[] { r, c };
            }
            seen[nr][nc] = true;
            r = nr; c = nc;
        }
    }
}
