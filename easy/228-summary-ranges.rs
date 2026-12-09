// LeetCode 228. Summary Ranges — Easy
// https://leetcode.com/problems/summary-ranges/
// Submission 2213121433 — Accepted, Rust

// My thinking: walk the numbers once, keeping the
// start of the current run. A run ends when the
// next number is not one bigger — then I write it
// down as a single number or as start->end.
impl Solution {
    pub fn summary_ranges(nums: Vec<i32>) -> Vec<String> {
        let mut ranges = Vec::new();
        let mut i = 0usize;
        let n = nums.len();
        while i < n {
            let start = nums[i];
            while i + 1 < n && nums[i + 1] == nums[i] + 1 {
                i += 1;
            }
            let end = nums[i];
            if start == end {
                ranges.push(start.to_string());
            } else {
                ranges.push(format!("{}->{}", start, end));
            }
            i += 1;
        }
        ranges
    }
}
