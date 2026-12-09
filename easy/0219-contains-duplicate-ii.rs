// LeetCode 219. Contains Duplicate II — Easy
// https://leetcode.com/problems/contains-duplicate-ii/
// Submission 2213118222 — Accepted, Rust

// My thinking: I remember the last index where I saw
// each number. When I see a number again, I check
// how far apart the two positions are — if it is k
// or less, I have found it.
impl Solution {
    pub fn contains_nearby_duplicate(nums: Vec<i32>, k: i32) -> bool {
        let mut last_seen: std::collections::HashMap<i32, usize> = std::collections::HashMap::new();
        for (i, &num) in nums.iter().enumerate() {
            if let Some(&prev) = last_seen.get(&num) {
                if i - prev <= k as usize {
                    return true;
                }
            }
            last_seen.insert(num, i);
        }
        false
    }
}
