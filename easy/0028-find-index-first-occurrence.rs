// LeetCode 28. Find the Index of the First Occurrence in a String — Easy
// https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
// Submission 2213061595 — Accepted, Rust

// My thinking: I just need the first place where the
// needle appears inside the haystack. Rust's find
// does exactly that and returns -1 when it is not there.
impl Solution {
    pub fn str_str(haystack: String, needle: String) -> i32 {
        match haystack.find(&needle) {
            Some(i) => i as i32,
            None => -1,
        }
    }
}
