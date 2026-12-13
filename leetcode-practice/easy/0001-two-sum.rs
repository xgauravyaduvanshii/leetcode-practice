// LeetCode 1. Two Sum — Easy
// https://leetcode.com/problems/two-sum/
// Submission 2213048028 — Accepted, Rust

// My thinking: for every number, I just need the other number
// that adds up to the target. So I keep the numbers I have
// already seen in a map, with their index. If the number I
// need is already there, I have my answer.
impl Solution {
    pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> {
        let mut seen: std::collections::HashMap<i32, usize> = std::collections::HashMap::new();
        for (i, &n) in nums.iter().enumerate() {
            let need = target - n;
            if let Some(&j) = seen.get(&need) {
                return vec![j as i32, i as i32];
            }
            seen.insert(n, i);
        }
        vec![]
    }
}
