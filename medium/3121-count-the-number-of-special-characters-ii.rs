// LeetCode 3121. Count the Number of Special Characters II — Medium
// https://leetcode.com/problems/count-the-number-of-special-characters-ii/
// Submission 2206708374 — Accepted, Rust
//
// My thinking: same idea as the Python version — a letter counts
// when its last lowercase position comes before its first
// uppercase position, so record both per letter in one pass and
// check each letter once.

impl Solution {
    pub fn number_of_special_chars(word: String) -> i32 {
        let mut first_upper = [-1i32; 26];
        let mut last_lower = [-1i32; 26];
        for (i, ch) in word.chars().enumerate() {
            if ch.is_ascii_lowercase() {
                last_lower[(ch as u8 - b'a') as usize] = i as i32;
            } else if ch.is_ascii_uppercase() {
                let idx = (ch as u8 - b'A') as usize;
                if first_upper[idx] == -1 {
                    first_upper[idx] = i as i32;
                }
            }
        }
        let mut ans = 0;
        for c in 0..26 {
            if last_lower[c] != -1 && first_upper[c] != -1 && last_lower[c] < first_upper[c] {
                ans += 1;
            }
        }
        ans
    }
}
