// 3254. Find the Power of K-Size Subarrays I (Medium)
// https://leetcode.com/problems/find-the-power-of-k-size-subarrays-i/
// Submission 2206959647 -- Accepted, Rust

impl Solution {
    pub fn results_array(nums: Vec<i32>, k: i32) -> Vec<i32> {
        // My thinking:
        // Same window check as the Python version: a window counts only when
        // each step rises by exactly one, and then its power is its last
        // element; otherwise -1. With n at most 500 the direct scan is fine.
        let n = nums.len();
        let k = k as usize;
        let mut ans = Vec::with_capacity(n - k + 1);
        for i in 0..=n - k {
            let mut good = true;
            for j in i..i + k - 1 {
                if nums[j + 1] != nums[j] + 1 {
                    good = false;
                    break;
                }
            }
            ans.push(if good { nums[i + k - 1] } else { -1 });
        }
        ans
    }
}
