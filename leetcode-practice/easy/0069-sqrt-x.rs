// LeetCode 69. Sqrt(x) — Easy
// https://leetcode.com/problems/sqrtx/
// Submission 2213072789 — Accepted, Rust

// My thinking: I cannot use pow or sqrt here, so I use
// binary search. I look for the biggest number whose
// square is still less than or equal to x — that is
// the integer square root.
impl Solution {
    pub fn my_sqrt(x: i32) -> i32 {
        if x < 2 {
            return x;
        }
        let mut left: i64 = 1;
        let mut right: i64 = (x / 2) as i64;
        let mut ans: i64 = 0;
        while left <= right {
            let mid = (left + right) / 2;
            if mid * mid == x as i64 {
                return mid as i32;
            } else if mid * mid < x as i64 {
                ans = mid;
                left = mid + 1;
            } else {
                right = mid - 1;
            }
        }
        ans as i32
    }
}
