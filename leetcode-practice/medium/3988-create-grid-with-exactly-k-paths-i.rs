// LeetCode 3988. Create Grid With Exactly K Paths I — Medium
// https://leetcode.com/problems/create-grid-with-exactly-k-paths-i/
// Submission 2209157863 — Accepted, Rust
//
// My thinking: the number of paths only depends on a small open
// block in the top-left corner, because everything after it is a
// single corridor that cannot add or split paths. For k == 1 the
// whole grid is just that corridor: the top row plus the right
// column. For k == 2 a 2x2 open block has exactly 2 paths. For
// k == 3 a 2x3 (or 3x2) open block has exactly 3 paths. For k == 4
// a 2x4 (or 4x2) block has 4 paths, and a 3x3 block with the two
// opposite corners blocked also has exactly 4. If the grid is too
// small for any of these shapes, or a single row or column cannot
// hold more than 1 path, the answer is empty. I build the block,
// then extend the corridor right along the block's bottom row and
// down the last column to the bottom-right corner.
impl Solution {
    pub fn create_grid(m: i32, n: i32, k: i32) -> Vec<String> {
        let m = m as usize;
        let n = n as usize;
        let k = k as usize;
        // k == 1: a single corridor (top row, then right column) gives exactly 1 path.
        if k == 1 {
            let mut g = vec![vec![b'#'; n]; m];
            for j in 0..n {
                g[0][j] = b'.';
            }
            for i in 0..m {
                g[i][n - 1] = b'.';
            }
            return g.iter().map(|row| String::from_utf8(row.to_vec()).unwrap()).collect();
        }
        if m == 1 || n == 1 {
            return vec![];
        }
        // Choose a small open block with exactly k paths from its top-left
        // corner to its bottom-right corner.
        let (gr, gc, blocked): (usize, usize, Vec<(usize, usize)>) = match k {
            2 => (2, 2, vec![]),
            3 => {
                if n >= 3 {
                    (2, 3, vec![])
                } else if m >= 3 {
                    (3, 2, vec![])
                } else {
                    return vec![];
                }
            }
            _ => {
                // k == 4
                if n >= 4 {
                    (2, 4, vec![])
                } else if m >= 4 {
                    (4, 2, vec![])
                } else if m >= 3 && n >= 3 {
                    (3, 3, vec![(0, 2), (2, 0)])
                } else {
                    return vec![];
                }
            }
        };
        let mut g = vec![vec![b'#'; n]; m];
        for i in 0..gr {
            for j in 0..gc {
                if !blocked.contains(&(i, j)) {
                    g[i][j] = b'.';
                }
            }
        }
        // Single corridor from the block's bottom-right cell to (m-1, n-1).
        let (mut i, mut j) = (gr - 1, gc - 1);
        while j < n - 1 {
            j += 1;
            g[i][j] = b'.';
        }
        while i < m - 1 {
            i += 1;
            g[i][j] = b'.';
        }
        g.iter().map(|row| String::from_utf8(row.to_vec()).unwrap()).collect()
    }
}
