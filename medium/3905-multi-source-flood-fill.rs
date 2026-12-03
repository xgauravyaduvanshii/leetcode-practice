// LeetCode 3905. Multi Source Flood Fill — Medium
// https://leetcode.com/problems/multi-source-flood-fill/
// Submission 2208890416 — Accepted, Rust (530/530 testcases)
//
// My thinking: same idea as the Python version — every source
// spreads its colour one cell per time step, so this is a
// multi-source breadth-first search done level by level. I start
// with all the source cells in one frontier (a cell listed twice
// keeps its largest colour and is queued once), then each round I
// look at every uncoloured neighbour of the current frontier and
// record the best colour reaching it — if several colours arrive
// in the same round the largest one wins. A cell is coloured the
// first round any colour reaches it, which is its earliest arrival
// time, so once coloured it never changes. Each cell is processed
// once, O(n * m) time.
use std::collections::HashMap;

impl Solution {
    pub fn color_grid(n: i32, m: i32, sources: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
        let (n, m) = (n as usize, m as usize);
        let mut grid = vec![vec![0i32; m]; n];
        let mut seen = vec![vec![false; m]; n];
        let mut frontier: Vec<(usize, usize)> = Vec::new();
        for s in &sources {
            let (r, c, color) = (s[0] as usize, s[1] as usize, s[2]);
            if color > grid[r][c] {
                grid[r][c] = color;
            }
            if !seen[r][c] {
                seen[r][c] = true;
                frontier.push((r, c));
            }
        }
        let dirs = [(1i32, 0i32), (-1, 0), (0, 1), (0, -1)];
        while !frontier.is_empty() {
            let mut cand: HashMap<(usize, usize), i32> = HashMap::new();
            for &(r, c) in &frontier {
                for (dr, dc) in dirs {
                    let nr = r as i32 + dr;
                    let nc = c as i32 + dc;
                    if nr >= 0 && nr < n as i32 && nc >= 0 && nc < m as i32 {
                        let (nr, nc) = (nr as usize, nc as usize);
                        if grid[nr][nc] == 0 {
                            let e = cand.entry((nr, nc)).or_insert(0);
                            if grid[r][c] > *e {
                                *e = grid[r][c];
                            }
                        }
                    }
                }
            }
            let mut next_frontier = Vec::new();
            for ((r, c), color) in cand {
                grid[r][c] = color;
                next_frontier.push((r, c));
            }
            frontier = next_frontier;
        }
        grid
    }
}
