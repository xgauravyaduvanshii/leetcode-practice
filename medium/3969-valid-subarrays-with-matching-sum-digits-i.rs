// LeetCode 3969. Valid Subarrays With Matching Sum Digits I — Medium
// https://leetcode.com/problems/valid-subarrays-with-matching-sum-digits-i/
// Submission 2209106818 — Accepted, Rust
//
// My thinking: same idea as the Python version — a subarray is valid
// when its sum's units digit and its leading digit are both x. I try
// every start index and extend the end one step at a time, keeping a
// running sum so each subarray costs O(1) to check. The units digit
// is sum % 10; the leading digit comes from dividing by 10 until only
// one digit is left. The running sum is kept in i64 so it cannot
// overflow.
impl Solution {
    pub fn count_valid_subarrays(nums: Vec<i32>, x: i32) -> i32 {
        let n = nums.len();
        let mut ans = 0;
        for i in 0..n {
            let mut s: i64 = 0;
            for j in i..n {
                s += nums[j] as i64;
                if s % 10 == x as i64 {
                    let mut t = s;
                    while t >= 10 {
                        t /= 10;
                    }
                    if t == x as i64 {
                        ans += 1;
                    }
                }
            }
        }
        ans
    }
}
