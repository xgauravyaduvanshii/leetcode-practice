// LeetCode 35. Search Insert Position — Easy
// https://leetcode.com/problems/search-insert-position/
// Submission 2213066034 — Accepted, Rust

// My thinking: the array is sorted, so binary search is
// the natural fit. I keep narrowing the range until I
// either find the target, or the left pointer lands
// exactly where the target should be inserted.
impl Solution {
    pub fn search_insert(nums: Vec<i32>, target: i32) -> i32 {
        let mut left = 0i32;
        let mut right = nums.len() as i32 - 1;
        while left <= right {
            let mid = (left + right) / 2;
            if nums[mid as usize] == target {
                return mid;
            } else if nums[mid as usize] < target {
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        left
    }
}
