// LeetCode 2952. Minimum Number of Coins to be Added — Medium
// https://leetcode.com/problems/minimum-number-of-coins-to-be-added/
// Submission 2206132130 — Accepted, Rust
//
// My thinking: same idea as the Python version — the patching-array
// greedy. Keep the smallest unmakeable value `miss`; a coin at most
// miss extends the reachable range, otherwise add a coin of value
// miss (doubling the range) and count one. `miss` is i64 so the
// doubling cannot overflow.
impl Solution {
    pub fn minimum_added_coins(coins: Vec<i32>, target: i32) -> i32 {
        let mut coins = coins;
        coins.sort();
        let mut miss: i64 = 1;
        let mut ans = 0;
        let mut i = 0usize;
        while miss <= target as i64 {
            if i < coins.len() && (coins[i] as i64) <= miss {
                miss += coins[i] as i64;
                i += 1;
            } else {
                ans += 1;
                miss *= 2;
            }
        }
        ans
    }
}
