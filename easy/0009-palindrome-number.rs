// LeetCode 9. Palindrome Number — Easy
// https://leetcode.com/problems/palindrome-number/
// Submission 2213050672 — Accepted, Rust

// My thinking: a negative number can never be a palindrome
// because of the minus sign. For the rest, I build the
// number backwards, digit by digit, and check if it
// matches the original.
impl Solution {
    pub fn is_palindrome(x: i32) -> bool {
        if x < 0 {
            return false;
        }
        let original = x as i64;
        let mut rev: i64 = 0;
        let mut n = x as i64;
        while n > 0 {
            rev = rev * 10 + n % 10;
            n /= 10;
        }
        rev == original
    }
}
