// LeetCode 70. Climbing Stairs — Easy
// https://leetcode.com/problems/climbing-stairs/
// Submission 2213073935 — Accepted, Rust

// My thinking: to reach step n I must come from step
// n-1 (one step) or step n-2 (two steps), so the
// number of ways is just the sum of those two.
// That is the Fibonacci pattern, so I keep only
// the last two counts and roll them forward.
impl Solution {
    pub fn climb_stairs(n: i32) -> i32 {
        let (mut a, mut b) = (1, 1);
        for _ in 1..n {
            let next = a + b;
            a = b;
            b = next;
        }
        b
    }
}
