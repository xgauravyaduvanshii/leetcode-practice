// LeetCode 169. Majority Element — Easy
// https://leetcode.com/problems/majority-element/
// Submission 2213109612 — Accepted, Rust

// My thinking: Boyer-Moore voting. I keep a candidate
// and a count. Every time I see the candidate I add
// one, otherwise I take one away. When the count hits
// zero I pick a new candidate. The majority element
// appears more than half the time, so it cannot be
// voted out completely — it is the one left at the end.
impl Solution {
    pub fn majority_element(nums: Vec<i32>) -> i32 {
        let mut count = 0;
        let mut candidate = 0;
        for num in nums {
            if count == 0 {
                candidate = num;
            }
            if num == candidate {
                count += 1;
            } else {
                count -= 1;
            }
        }
        candidate
    }
}
