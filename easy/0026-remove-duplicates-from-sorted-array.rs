// LeetCode 26. Remove Duplicates from Sorted Array — Easy
// https://leetcode.com/problems/remove-duplicates-from-sorted-array/
// Submission 2213058081 — Accepted, Rust

// My thinking: the array is sorted, so duplicates sit
// next to each other. I keep a write pointer for where
// the next unique number should go, and scan with a
// read pointer — whenever I see a number different
// from the one just before it, it is new, so I write it.
impl Solution {
    pub fn remove_duplicates(nums: &mut Vec<i32>) -> i32 {
        if nums.is_empty() {
            return 0;
        }
        let mut write = 1;
        for read in 1..nums.len() {
            if nums[read] != nums[read - 1] {
                nums[write] = nums[read];
                write += 1;
            }
        }
        write as i32
    }
}
