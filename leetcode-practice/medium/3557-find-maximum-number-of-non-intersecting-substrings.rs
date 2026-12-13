// 3557. Find Maximum Number of Non Intersecting Substrings (Medium)
// https://leetcode.com/problems/find-maximum-number-of-non-intersecting-substrings/
// Submission 2207716379 -- Accepted, Rust (747/747)

impl Solution {
    pub fn max_substrings(word: String) -> i32 {
        // My thinking:
        // Same interval-scheduling DP as the Python version: dp[i] is
        // the best count inside the prefix word[:i]. Either the
        // character at i is skipped, giving dp[i], or a substring
        // ends at i. For a substring ending at i, the best start is
        // the latest previous occurrence of word[i] at distance at
        // least 3 -- dp is nondecreasing, so the latest start leaves
        // the longest prefix and can only help. Only the last three
        // occurrences can matter: the latest is at distance >= 1,
        // the next at >= 2, the third at >= 3, so one of them is
        // always far enough when any valid start exists. Taking
        // dp[j] + 1 for that start, or skipping, gives dp[i + 1];
        // the answer is dp[n].
        let w: Vec<char> = word.chars().collect();
        let n = w.len();
        let mut dp = vec![0i32; n + 1];
        let mut last: Vec<Vec<usize>> = vec![Vec::new(); 26];
        for i in 0..n {
            dp[i + 1] = dp[i];
            let k = (w[i] as u8 - b'a') as usize;
            for &j in last[k].iter().rev().take(3) {
                if i - j >= 3 {
                    dp[i + 1] = dp[i + 1].max(dp[j] + 1);
                    break;
                }
            }
            last[k].push(i);
        }
        dp[n]
    }
}
