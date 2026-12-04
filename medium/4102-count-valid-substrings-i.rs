// LeetCode 4102. Count Valid Substrings I — Medium
// https://leetcode.com/problems/count-valid-substrings-i/
// Submission 2209485457 — Accepted, Rust
//
// My thinking: same idea as the Python version — a substring is
// valid when it does not contain "abc" as a substring. For each
// right end r I keep p, the start of the latest "abc" ending at or
// before r. A substring ending at r is valid exactly when its start
// is after p, and there are r - p such starts, so I add r - p to the
// answer.
impl Solution {
    pub fn count_valid_substrings(s: String) -> i64 {
        let b = s.as_bytes();
        let mut ans: i64 = 0;
        let mut p: i64 = -1;
        for r in 0..b.len() {
            if r >= 2 && b[r - 2] == b'a' && b[r - 1] == b'b' && b[r] == b'c' {
                p = (r - 2) as i64;
            }
            ans += r as i64 - p;
        }
        ans
    }
}
