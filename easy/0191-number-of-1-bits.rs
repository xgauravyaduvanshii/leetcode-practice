// LeetCode 191. Number of 1 Bits — Easy
// https://leetcode.com/problems/number-of-1-bits/
// Submission 2213112809 — Accepted, Rust

// My thinking: I look at the last bit of the number —
// if it is 1, I count it — then I shift the number
// right by one and do the same again until nothing
// is left. Rust's count_ones does exactly that walk.
// LeetCode's Rust template declares this one with i32,
// so I cast to u32 for the bit work and back at the end.
impl Solution {
    pub fn hamming_weight(n: i32) -> i32 {
        (n as u32).count_ones() as i32
    }
}
