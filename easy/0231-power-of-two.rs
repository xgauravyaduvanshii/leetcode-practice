// LeetCode 231. Power of Two — Easy
// https://leetcode.com/problems/power-of-two/
// Submission 2213122176 — Accepted, Rust

// My thinking: a power of two has exactly one bit set.
// So n and (n - 1) share no bits at all — their AND
// is zero. I also have to rule out zero and negatives
// first.
impl Solution {
    pub fn is_power_of_two(n: i32) -> bool {
        n > 0 && (n & (n - 1)) == 0
    }
}
