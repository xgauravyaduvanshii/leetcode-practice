// 3286. Find a Safe Walk Through a Grid (Medium)
// https://leetcode.com/problems/find-a-safe-walk-through-a-grid/
// Submission 2206977890 -- Accepted, Rust

use std::cmp::Reverse;
use std::collections::BinaryHeap;

impl Solution {
    pub fn find_safe_walk(grid: Vec<Vec<i32>>, health: i32) -> bool {
        // My thinking:
        // Same cheapest-damage idea as the Python version: Dijkstra over
        // the grid where entering a cell costs its grid value, and the
        // walk survives exactly when the cheapest damage to the last cell
        // is less than the starting health.
        let m = grid.len();
        let n = grid[0].len();
        let inf = i32::MAX;
        let mut dist = vec![vec![inf; n]; m];
        dist[0][0] = grid[0][0];
        let mut pq = BinaryHeap::new();
        pq.push((Reverse(grid[0][0]), 0usize, 0usize));
        while let Some((Reverse(d), i, j)) = pq.pop() {
            if d != dist[i][j] {
                continue;
            }
            if i == m - 1 && j == n - 1 {
                return d < health;
            }
            for (di, dj) in [(1i32, 0i32), (-1, 0), (0, 1), (0, -1)] {
                let ni = i as i32 + di;
                let nj = j as i32 + dj;
                if ni >= 0 && ni < m as i32 && nj >= 0 && nj < n as i32 {
                    let (ni, nj) = (ni as usize, nj as usize);
                    let nd = d + grid[ni][nj];
                    if nd < dist[ni][nj] && nd < health {
                        dist[ni][nj] = nd;
                        pq.push((Reverse(nd), ni, nj));
                    }
                }
            }
        }
        false
    }
}
