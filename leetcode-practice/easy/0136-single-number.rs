// LeetCode 136. Single Number — Easy
// https://leetcode.com/problems/single-number/
// Submission 2213096981 — Accepted, Rust

// My thinking: XOR is perfect here — a number XORed
// with itself is 0, and 0 XORed with a number is that
// number. So every pair cancels itself out, and the
// one number left standing is the answer.
impl Solution {
    pub fn single_number(nums: Vec<i32>) -> i32 {
        nums.iter().fold(0, |acc, &n| acc ^ n)
    }
}
