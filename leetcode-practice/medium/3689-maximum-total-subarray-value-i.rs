// LeetCode 3689. Maximum Total Subarray Value I — Medium
// https://leetcode.com/problems/maximum-total-subarray-value-i/
// Submission 2208119258 — Accepted, Rust (937/937)
//
// My thinking: same idea as the Python version — the whole
// array attains the largest possible subarray value, its
// global maximum minus its global minimum, and the same
// subarray may be chosen more than once, so I choose the
// whole array k times. The answer is k * (max - min); the
// product can reach 10^14, so it is computed in i64.
// O(n) time, O(1) extra space.
impl Solution {
    pub fn max_total_value(nums: Vec<i32>, k: i32) -> i64 {
        let max_value = *nums.iter().max().unwrap() as i64;
        let min_value = *nums.iter().min().unwrap() as i64;
        k as i64 * (max_value - min_value)
    }
}
