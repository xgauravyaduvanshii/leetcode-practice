// LeetCode 66. Plus One — Easy
// https://leetcode.com/problems/plus-one/
// Submission 2213069705 — Accepted, Rust

// My thinking: start from the last digit and add one.
// If it is not 9, I am done. If it is 9 it becomes 0
// and the carry moves left. If every digit was 9,
// I need a new 1 at the front.
impl Solution {
    pub fn plus_one(mut digits: Vec<i32>) -> Vec<i32> {
        for i in (0..digits.len()).rev() {
            if digits[i] < 9 {
                digits[i] += 1;
                return digits;
            }
            digits[i] = 0;
        }
        let mut ans = vec![1];
        ans.extend(digits);
        ans
    }
}
