// LeetCode 2914. Minimum Number of Changes to Make Binary String Beautiful — Medium
// https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/
// Submission 2206013935 — Accepted, Rust
//
// My thinking: same idea as the Python version — cut the string
// into pairs; each pair with two different characters needs
// exactly one change, and pairs never interfere.
impl Solution {
    pub fn min_changes(s: String) -> i32 {
        let b = s.as_bytes();
        let mut changes = 0;
        for i in (0..b.len()).step_by(2) {
            if b[i] != b[i + 1] {
                changes += 1;
            }
        }
        changes
    }
}
