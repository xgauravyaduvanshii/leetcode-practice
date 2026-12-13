// LeetCode 3075. Maximize Happiness of Selected Children — Medium
// https://leetcode.com/problems/maximize-happiness-of-selected-children/
// Submission 2206414940 — Accepted, Rust
//
// My thinking: same idea as the Python version — sort descending,
// then the i-th pick is worth its value minus i (floored at zero),
// and the first k picks are the best. The sum can exceed 32 bits,
// so it is accumulated in i64.
impl Solution {
    pub fn maximum_happiness_sum(mut happiness: Vec<i32>, k: i32) -> i64 {
        happiness.sort_unstable_by(|a, b| b.cmp(a));
        let mut ans: i64 = 0;
        for i in 0..k as usize {
            let v = happiness[i] as i64 - i as i64;
            if v > 0 {
                ans += v;
            }
        }
        ans
    }
}
