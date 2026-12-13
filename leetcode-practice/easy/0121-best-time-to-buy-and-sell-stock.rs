// LeetCode 121. Best Time to Buy and Sell Stock — Easy
// https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
// Submission 2213093215 — Accepted, Rust

// My thinking: I only need the cheapest price I have
// seen so far. Every day I check: if today is cheaper,
// that becomes my new buy price. Otherwise, selling
// today would give me today's price minus that cheapest
// price — if that is better than my best profit so far,
// I keep it.
impl Solution {
    pub fn max_profit(prices: Vec<i32>) -> i32 {
        let mut cheapest = i32::MAX;
        let mut best = 0;
        for price in prices {
            if price < cheapest {
                cheapest = price;
            } else if price - cheapest > best {
                best = price - cheapest;
            }
        }
        best
    }
}
