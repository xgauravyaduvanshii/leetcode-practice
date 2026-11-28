// LeetCode 2786. Visit Array Positions to Maximize Score — Medium
// https://leetcode.com/problems/visit-array-positions-to-maximize-score/
// Submission 2205283278 — Accepted, Rust
//
// My thinking: same idea as the Python version — the walk
// starts at position 0; keep the best score ending in an
// even value and one ending in an odd value, extending the
// same parity for free or the opposite parity paying x.
impl Solution {
    pub fn max_score(nums: Vec<i32>, x: i32) -> i64 {
        const NEG: i64 = -1_000_000_000_000_000_000;
        let x = x as i64;
        let mut best_even = if nums[0] % 2 == 0 { nums[0] as i64 } else { NEG };
        let mut best_odd = if nums[0] % 2 == 1 { nums[0] as i64 } else { NEG };
        for &v in &nums[1..] {
            let v = v as i64;
            if v % 2 == 0 {
                best_even = v + best_even.max(best_odd - x);
            } else {
                best_odd = v + best_odd.max(best_even - x);
            }
        }
        best_even.max(best_odd)
    }
}
