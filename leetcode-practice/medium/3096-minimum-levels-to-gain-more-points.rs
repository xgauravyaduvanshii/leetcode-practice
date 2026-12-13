// LeetCode 3096. Minimum Levels to Gain More Points — Medium
// https://leetcode.com/problems/minimum-levels-to-gain-more-points/
// Submission 2206598449 — Accepted, Rust
//
// My thinking: same idea as the Python version — score each level
// +1 or -1, walk the prefix sums, and return the first split
// (leaving at least one level for Bob) where twice Alice's prefix
// beats the total, which is exactly when her score tops Bob's.
// -1 when no split does.

impl Solution {
    pub fn minimum_levels(possible: Vec<i32>) -> i32 {
        let total: i32 = possible.iter().map(|&x| if x == 1 { 1 } else { -1 }).sum();
        let mut prefix = 0;
        for (i, &x) in possible.iter().enumerate() {
            if i == possible.len() - 1 {
                break;
            }
            prefix += if x == 1 { 1 } else { -1 };
            if 2 * prefix > total {
                return (i + 1) as i32;
            }
        }
        -1
    }
}
