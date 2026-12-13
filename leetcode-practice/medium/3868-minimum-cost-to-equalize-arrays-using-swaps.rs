// LeetCode 3868. Minimum Cost to Equalize Arrays Using Swaps — Medium
// https://leetcode.com/problems/minimum-cost-to-equalize-arrays-using-swaps/
// Submission 2208829127 — Accepted, Rust (960/960)
//
// My thinking: swapping inside one array is free, so only the multisets
// of the two arrays matter — the arrays just need the same count of each
// value. If any value appears an odd number of times across both arrays,
// the counts can never be split evenly and the answer is -1. Otherwise,
// each cross-array swap at one index fixes two misplaced values (one in
// each direction), so the cost is the total count difference summed over
// all values, divided by 4.
use std::collections::HashMap;

impl Solution {
    pub fn min_cost(nums1: Vec<i32>, nums2: Vec<i32>) -> i32 {
        let mut count1: HashMap<i32, i32> = HashMap::new();
        let mut count2: HashMap<i32, i32> = HashMap::new();
        for value in nums1 {
            *count1.entry(value).or_insert(0) += 1;
        }
        for value in nums2 {
            *count2.entry(value).or_insert(0) += 1;
        }
        let mut total_diff: i32 = 0;
        // Union of keys: a value present in both maps must be counted
        // once, so skip count2 keys already seen in count1.
        for value in count1
            .keys()
            .chain(count2.keys().filter(|v| !count1.contains_key(v)))
        {
            let c1: i32 = *count1.get(value).unwrap_or(&0);
            let c2: i32 = *count2.get(value).unwrap_or(&0);
            if (c1 + c2) % 2 == 1 {
                return -1;
            }
            total_diff += (c1 - c2).abs();
        }
        total_diff / 4
    }
}
