// LeetCode 2812. Find the Safest Path in a Grid — Medium
// https://leetcode.com/problems/find-the-safest-path-in-a-grid/
// Submission 2205314528 — Accepted, Rust
//
// My thinking: same idea as the Python version — multi-source
// BFS for the distance to the nearest thief, then a max-heap
// widest path where each cell's value is the minimum of its
// own distance and the best value reaching it.
use std::collections::{BinaryHeap, VecDeque};

impl Solution {
    pub fn maximum_safeness_factor(grid: Vec<Vec<i32>>) -> i32 {
        let n = grid.len();
        let mut dist = vec![vec![-1i32; n]; n];
        let mut q = VecDeque::new();
        for r in 0..n {
            for c in 0..n {
                if grid[r][c] == 1 {
                    dist[r][c] = 0;
                    q.push_back((r, c));
                }
            }
        }
        while let Some((r, c)) = q.pop_front() {
            for (dr, dc) in [(1i32, 0i32), (-1, 0), (0, 1), (0, -1)] {
                let nr = r as i32 + dr;
                let nc = c as i32 + dc;
                if nr >= 0 && nr < n as i32 && nc >= 0 && nc < n as i32 {
                    let (nr, nc) = (nr as usize, nc as usize);
                    if dist[nr][nc] == -1 {
                        dist[nr][nc] = dist[r][c] + 1;
                        q.push_back((nr, nc));
                    }
                }
            }
        }
        let mut best = vec![vec![-1i32; n]; n];
        best[0][0] = dist[0][0];
        let mut heap = BinaryHeap::new();
        heap.push((dist[0][0], 0usize, 0usize));
        while let Some((val, r, c)) = heap.pop() {
            if (r, c) == (n - 1, n - 1) {
                return val;
            }
            if val < best[r][c] {
                continue;
            }
            for (dr, dc) in [(1i32, 0i32), (-1, 0), (0, 1), (0, -1)] {
                let nr = r as i32 + dr;
                let nc = c as i32 + dc;
                if nr >= 0 && nr < n as i32 && nc >= 0 && nc < n as i32 {
                    let (nr, nc) = (nr as usize, nc as usize);
                    let nv = val.min(dist[nr][nc]);
                    if nv > best[nr][nc] {
                        best[nr][nc] = nv;
                        heap.push((nv, nr, nc));
                    }
                }
            }
        }
        best[n - 1][n - 1]
    }
}
