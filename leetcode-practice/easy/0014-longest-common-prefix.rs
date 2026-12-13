// LeetCode 14. Longest Common Prefix — Easy
// https://leetcode.com/problems/longest-common-prefix/
// Submission 2213054517 — Accepted, Rust

// My thinking: start by assuming the whole first word is
// the prefix. Then check it against every other word —
// if a word does not start with it, chop one letter off
// the end and try again. If nothing is left, there is
// no common prefix at all.
impl Solution {
    pub fn longest_common_prefix(strs: Vec<String>) -> String {
        if strs.is_empty() {
            return String::new();
        }
        let mut prefix = strs[0].clone();
        for word in strs.iter().skip(1) {
            while !word.starts_with(&prefix) {
                prefix.pop();
                if prefix.is_empty() {
                    return String::new();
                }
            }
        }
        prefix
    }
}
