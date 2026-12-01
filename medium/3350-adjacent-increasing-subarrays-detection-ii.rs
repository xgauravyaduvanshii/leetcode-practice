// 3350. Adjacent Increasing Subarrays Detection II (Medium)
// https://leetcode.com/problems/adjacent-increasing-subarrays-detection-ii/
// Submission 2207132743 -- Accepted, Rust

impl Solution {
    pub fn max_increasing_subarrays(nums: Vec<i32>) -> i32 {
        // My thinking:
        // Same as the Python version: for each split between two
        // neighbours, the two adjacent subarrays of length k have to sit
        // on either side of it — the left one ends at the split and the
        // right one starts at it. I precompute, for every index, how long
        // the strictly increasing run ending there is, and how long the
        // strictly increasing run starting there is. At a split the best
        // k is just the smaller of the two runs, and the answer is the
        // largest of those over all splits. A single element always
        // counts, so the answer is at least 1.
        let n = nums.len();
        let mut up = vec![1; n];
        for i in 1..n {
            if nums[i] > nums[i - 1] {
                up[i] = up[i - 1] + 1;
            }
        }
        let mut down = vec![1; n];
        for i in (0..n - 1).rev() {
            if nums[i] < nums[i + 1] {
                down[i] = down[i + 1] + 1;
            }
        }
        let mut ans = 0;
        for i in 1..n {
            ans = ans.max(up[i - 1].min(down[i]));
        }
        ans
    }
}
