// LeetCode 3025. Find the Number of Ways to Place People I — Medium
// https://leetcode.com/problems/find-the-number-of-ways-to-place-people-i/
// Submission 2206376681 — Accepted, Rust
//
// My thinking: same idea as the Python version — try every ordered
// pair (A, B) with A up and to the left of B, and keep it only when
// no third point lies inside the rectangle they span, borders
// included.
impl Solution {
    pub fn number_of_pairs(points: Vec<Vec<i32>>) -> i32 {
        let n = points.len();
        let mut ans = 0;
        for a in 0..n {
            for b in 0..n {
                if a == b {
                    continue;
                }
                let (ax, ay) = (points[a][0], points[a][1]);
                let (bx, by) = (points[b][0], points[b][1]);
                if ax > bx || ay < by {
                    continue;
                }
                let mut ok = true;
                for c in 0..n {
                    if c == a || c == b {
                        continue;
                    }
                    let (cx, cy) = (points[c][0], points[c][1]);
                    if cx >= ax && cx <= bx && cy >= by && cy <= ay {
                        ok = false;
                        break;
                    }
                }
                if ok {
                    ans += 1;
                }
            }
        }
        ans
    }
}
