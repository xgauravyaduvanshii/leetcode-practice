// LeetCode 4014. Minimum Total Price After Applying Discounts — Medium
// https://leetcode.com/problems/minimum-total-price-after-applying-discounts/
// Submission 2209267368 — Accepted, Rust
//
// My thinking: same idea as the Python version — the saving from
// pairing a price p with a discount d is p * d / 100, so the biggest
// saving comes from pairing the biggest discount with the biggest
// price. Sort both descending, pair them off, and subtract the total
// saving from the sum of all prices. Extra discounts or prices
// beyond the shorter list simply go unused / undiscounted.
impl Solution {
    pub fn min_price(prices: Vec<i32>, discounts: Vec<i32>) -> f64 {
        let mut prices = prices;
        let mut discounts = discounts;
        prices.sort_by(|a, b| b.cmp(a));
        discounts.sort_by(|a, b| b.cmp(a));
        let total: f64 = prices.iter().map(|&x| x as f64).sum();
        let saving: f64 = prices.iter().zip(discounts.iter()).map(|(&p, &d)| p as f64 * d as f64 / 100.0).sum();
        total - saving
    }
}
