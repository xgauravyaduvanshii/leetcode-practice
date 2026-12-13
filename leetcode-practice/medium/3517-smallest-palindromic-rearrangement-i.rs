// LeetCode 3517. Smallest Palindromic Rearrangement I — Medium
// https://leetcode.com/problems/smallest-palindromic-rearrangement-i/
// Submission 2207561485 — Accepted, Rust (930/930)
//
// My thinking: same idea as the Python version — s is guaranteed
// palindromic, so at most one character has an odd count. The
// smallest palindromic rearrangement puts the lexicographically
// smallest half first: take half of each character's count, in
// alphabetical order, as the left half; the odd-count character (if
// any) sits in the middle; the right half is the left half reversed.
// Any other palindrome would have a larger character earlier in its
// first half.
impl Solution {
    pub fn smallest_palindrome(s: String) -> String {
        let mut cnt = [0i32; 26];
        for b in s.bytes() {
            cnt[(b - b'a') as usize] += 1;
        }
        let mut half = String::new();
        let mut mid = String::new();
        for i in 0..26 {
            for _ in 0..cnt[i] / 2 {
                half.push((b'a' + i as u8) as char);
            }
            if cnt[i] % 2 == 1 {
                mid.push((b'a' + i as u8) as char);
            }
        }
        let rev: String = half.chars().rev().collect();
        format!("{}{}{}", half, mid, rev)
    }
}
