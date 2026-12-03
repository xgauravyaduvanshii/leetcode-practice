// LeetCode 3926. Count Valid Word Occurrences — Medium
// https://leetcode.com/problems/count-valid-word-occurrences/
// Submission 2208905518 — Accepted, Rust (679/679 testcases)
//
// My thinking: same idea as the Python version — I join the chunks
// into one string and scan it once, cutting it into words. A word
// is a maximal run of lowercase letters where a hyphen only joins
// when the characters on both sides of it are lowercase letters —
// any other hyphen, and any space, ends the word. I tally each word
// in a hash map as I find it, then answer every query by looking
// its word up in the map, which is O(total length) time.
use std::collections::HashMap;

impl Solution {
    pub fn count_word_occurrences(chunks: Vec<String>, queries: Vec<String>) -> Vec<i32> {
        let s: String = chunks.concat();
        let bytes = s.as_bytes();
        let n = bytes.len();
        let mut freq: HashMap<String, i32> = HashMap::new();
        let mut i = 0;
        while i < n {
            if bytes[i].is_ascii_lowercase() {
                let mut j = i;
                while j < n
                    && (bytes[j].is_ascii_lowercase()
                        || (bytes[j] == b'-'
                            && j > 0
                            && j + 1 < n
                            && bytes[j - 1].is_ascii_lowercase()
                            && bytes[j + 1].is_ascii_lowercase()))
                {
                    j += 1;
                }
                let word = &s[i..j];
                *freq.entry(word.to_string()).or_insert(0) += 1;
                i = j;
            } else {
                i += 1;
            }
        }
        queries
            .iter()
            .map(|q| *freq.get(q).unwrap_or(&0))
            .collect()
    }
}
