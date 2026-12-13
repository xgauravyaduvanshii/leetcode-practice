// LeetCode 3592. Inverse Coin Change — Medium
// https://leetcode.com/problems/inverse-coin-change/
// Submission 2207851767 — Accepted, Rust (718/718)
//
// My thinking: same idea as the Python version — ways[s] counts
// how many ways amount s can be made with the coins found so far.
// Amounts are considered in increasing order, so when I reach c,
// ways[c] is already final: if it equals numWays[c - 1] there is
// no coin c, if it is exactly one short then c is a coin and I
// fold it into the unbounded-knapsack counts, and any other gap
// is impossible. Counts run in i64 so intermediate values can
// never overflow while the input stays in range.
impl Solution {
    pub fn find_coins(num_ways: Vec<i32>) -> Vec<i32> {
        let n = num_ways.len();
        let mut ways = vec![0i64; n + 1];
        ways[0] = 1;
        let mut coins = Vec::new();
        for c in 1..=n {
            let target = num_ways[c - 1] as i64;
            if ways[c] == target {
                continue;
            }
            if ways[c] + 1 == target {
                coins.push(c as i32);
                for s in c..=n {
                    ways[s] += ways[s - c];
                }
                continue;
            }
            return Vec::new();
        }
        coins
    }
}
