// LeetCode 3185. Count Pairs That Form a Complete Day II — Medium
// https://leetcode.com/problems/count-pairs-that-form-a-complete-day-ii/
// Submission 2206757229 — Accepted, Rust
//
// My thinking: same idea as the Python version — only the
// remainders mod 24 matter; pair 0 with itself, 12 with
// itself, and each r in 1..11 with 24 - r.

impl Solution {
    pub fn count_complete_day_pairs(hours: Vec<i32>) -> i64 {
        let mut cnt = [0i64; 24];
        for h in hours {
            cnt[(h % 24) as usize] += 1;
        }
        let mut ans = cnt[0] * (cnt[0] - 1) / 2 + cnt[12] * (cnt[12] - 1) / 2;
        for r in 1..12 {
            ans += cnt[r] * cnt[24 - r];
        }
        ans
    }
}
