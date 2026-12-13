// LeetCode 27. Remove Element — Easy
// https://leetcode.com/problems/remove-element/
// Submission 2213060564 — Accepted, Rust

// My thinking: same two-pointer idea as the last one.
// I go through every number, and only keep the ones
// that are not the value to remove — I write them
// at the front, in order, and return how many I kept.
impl Solution {
    pub fn remove_element(nums: &mut Vec<i32>, val: i32) -> i32 {
        let mut write = 0;
        for read in 0..nums.len() {
            if nums[read] != val {
                nums[write] = nums[read];
                write += 1;
            }
        }
        write as i32
    }
}
