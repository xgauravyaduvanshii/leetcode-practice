// LeetCode 3665. Twisted Mirror Path Count — Medium
// https://leetcode.com/problems/twisted-mirror-path-count/
// Submission 2208060096 — Accepted, Rust (521/521)
//
// My thinking: same idea as the Python version — a step right
// or down is redirected by mirrors (right turns down, down
// turns right) until it lands on a non-mirror cell or leaves
// the grid, and a reflection chain always moves to larger row
// + column, so I precompute each step's landing in reverse
// row-major order: stepping right into a mirror at (i, j + 1)
// is the same as stepping down from that mirror cell, and
// stepping down into a mirror at (i + 1, j) is the same as
// stepping right from it. Then a DP in row-major order adds
// each cell's path count to its two landing cells (a landing
// is always later in row-major order), all modulo
// 1_000_000_007, and the answer is the count at the
// bottom-right cell. O(m * n) time, O(m * n) extra space.
impl Solution {
    pub fn unique_paths(grid: Vec<Vec<i32>>) -> i32 {
        const MOD: i64 = 1_000_000_007;
        let m = grid.len();
        let n = grid[0].len();
        let mut land_right: Vec<Vec<Option<(usize, usize)>>> = vec![vec![None; n]; m];
        let mut land_down: Vec<Vec<Option<(usize, usize)>>> = vec![vec![None; n]; m];
        for i in (0..m).rev() {
            for j in (0..n).rev() {
                if j + 1 < n {
                    land_right[i][j] = if grid[i][j + 1] == 0 {
                        Some((i, j + 1))
                    } else {
                        land_down[i][j + 1]
                    };
                }
                if i + 1 < m {
                    land_down[i][j] = if grid[i + 1][j] == 0 {
                        Some((i + 1, j))
                    } else {
                        land_right[i + 1][j]
                    };
                }
            }
        }
        let mut ways = vec![vec![0i64; n]; m];
        ways[0][0] = 1;
        for i in 0..m {
            for j in 0..n {
                let w = ways[i][j];
                if w == 0 {
                    continue;
                }
                for landing in [land_right[i][j], land_down[i][j]] {
                    if let Some((r, c)) = landing {
                        ways[r][c] = (ways[r][c] + w) % MOD;
                    }
                }
            }
        }
        ways[m - 1][n - 1] as i32
    }
}
