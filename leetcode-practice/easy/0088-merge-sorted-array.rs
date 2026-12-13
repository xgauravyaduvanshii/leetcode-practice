// LeetCode 88. Merge Sorted Array — Easy
// https://leetcode.com/problems/merge-sorted-array/
// Submission 2213077418 — Accepted, Rust

// My thinking: nums1 has room at the back, so I merge
// from the end backwards — that way I never overwrite a
// value in nums1 that I still need to compare.
impl Solution {
    pub fn merge(nums1: &mut Vec<i32>, m: i32, nums2: &mut Vec<i32>, n: i32) {
        let mut i = m - 1;
        let mut j = n - 1;
        let mut k = m + n - 1;
        while j >= 0 {
            if i >= 0 && nums1[i as usize] > nums2[j as usize] {
                nums1[k as usize] = nums1[i as usize];
                i -= 1;
            } else {
                nums1[k as usize] = nums2[j as usize];
                j -= 1;
            }
            k -= 1;
        }
    }
}
