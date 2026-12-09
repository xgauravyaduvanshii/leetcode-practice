// LeetCode 125. Valid Palindrome — Easy
// https://leetcode.com/problems/valid-palindrome/
// Submission 2213095945 — Accepted, Rust

// My thinking: two pointers, one from each end. I skip
// anything that is not a letter or a digit, and compare
// what is left in lowercase. If any pair does not match,
// it is not a palindrome.
impl Solution {
    pub fn is_palindrome(s: String) -> bool {
        let b = s.as_bytes();
        let mut left = 0usize;
        let mut right = b.len().saturating_sub(1);
        while left < right {
            while left < right && !b[left].is_ascii_alphanumeric() {
                left += 1;
            }
            while left < right && !b[right].is_ascii_alphanumeric() {
                right -= 1;
            }
            if b[left].to_ascii_lowercase() != b[right].to_ascii_lowercase() {
                return false;
            }
            left += 1;
            right = right.saturating_sub(1);
        }
        true
    }
}
