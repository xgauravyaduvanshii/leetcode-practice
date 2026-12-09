// LeetCode 190. Reverse Bits — Easy
// https://leetcode.com/problems/reverse-bits/
// Submission 2213111509 — Accepted, Rust

// My thinking: walk through the 32 bits of n from
// the right, and build the answer from the left —
// every bit we peel off n becomes the next bit of
// the answer. LeetCode's Rust template declares this
// one with i32, so I do the bit work in u32 and cast
// back at the end.
impl Solution {
    pub fn reverse_bits(n: i32) -> i32 {
        let mut n = n as u32;
        let mut answer: u32 = 0;
        for _ in 0..32 {
            answer = (answer << 1) | (n & 1);
            n >>= 1;
        }
        answer as i32
    }
}
