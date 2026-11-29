// LeetCode 2860. Happy Students — Medium
// https://leetcode.com/problems/happy-students/
// Submission 2205452325 — Accepted, Rust
//
// My thinking: same idea as the Python version — sort the
// numbers and try every group size k from 0 to n. The k
// smallest students are the best group of that size, and it
// is happy exactly when the two border checks hold:
// nums[k - 1] < k for the selected side and nums[k] > k
// for the unselected side.
impl Solution {
    pub fn count_ways(nums: Vec<i32>) -> i32 {
        let mut nums = nums;
        nums.sort();
        let n = nums.len() as i32;
        let mut ans = 0;
        for k in 0..=n {
            if k > 0 && nums[(k - 1) as usize] >= k {
                continue;
            }
            if k < n && nums[k as usize] <= k {
                continue;
            }
            ans += 1;
        }
        ans
    }
}
