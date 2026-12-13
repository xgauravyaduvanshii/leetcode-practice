// LeetCode 217. Contains Duplicate — Easy
// https://leetcode.com/problems/contains-duplicate/
// Submission 2213117461 — Accepted, Rust

// My thinking: if I put all the numbers in a set, any
// duplicates collapse into one entry. So if the set
// is smaller than the original list, there must have
// been a duplicate.
impl Solution {
    pub fn contains_duplicate(nums: Vec<i32>) -> bool {
        let set: std::collections::HashSet<i32> = nums.iter().cloned().collect();
        set.len() != nums.len()
    }
}
