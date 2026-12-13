// LeetCode 58. Length of Last Word — Easy
// https://leetcode.com/problems/length-of-last-word/
// Submission 2213068203 — Accepted, Rust

// My thinking: split the string on whitespace and the
// last piece is the last word — its length is the answer.
// Splitting also takes care of any trailing spaces.
impl Solution {
    pub fn length_of_last_word(s: String) -> i32 {
        s.split_whitespace().last().map(|w| w.len() as i32).unwrap_or(0)
    }
}
