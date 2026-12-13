// LeetCode 2767. Partition String Into Minimum Beautiful Substrings — Medium
// https://leetcode.com/problems/partition-string-into-minimum-beautiful-substrings/
// Submission 2205256518 — Accepted, Rust
//
// My thinking: same idea as the Python version — the only
// beautiful strings that fit are the binary forms of 5^0
// through 5^6, so scan from the right and extend with any
// beautiful prefix.
impl Solution {
    pub fn minimum_beautiful_substrings(s: String) -> i32 {
        let beautiful = ["1", "101", "11001", "1111101", "1001110001",
                         "110000110101", "11110100001001"];
        let n = s.len();
        let inf = 1_000_000_000;
        let mut dp = vec![inf; n + 1];
        dp[n] = 0;
        for i in (0..n).rev() {
            for j in i + 1..=n {
                if beautiful.contains(&&s[i..j]) && dp[j] != inf {
                    dp[i] = dp[i].min(1 + dp[j]);
                }
            }
        }
        if dp[0] == inf { -1 } else { dp[0] }
    }
}
