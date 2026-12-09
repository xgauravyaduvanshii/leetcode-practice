// LeetCode 7. Reverse Integer — Easy
// https://leetcode.com/problems/reverse-integer/
// Submission 2213049636 — Accepted, Rust

// My thinking: I reverse the digits one by one in 32-bit,
// using checked multiply and add — if any step would
// overflow the 32-bit signed range, the answer is 0.
impl Solution {
    pub fn reverse(x: i32) -> i32 {
        let mut n = x;
        let mut rev: i32 = 0;
        while n != 0 {
            let digit = n % 10;
            match rev.checked_mul(10).and_then(|r| r.checked_add(digit)) {
                Some(v) => rev = v,
                None => return 0,
            }
            n /= 10;
        }
        rev
    }
}
