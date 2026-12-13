// LeetCode 3043. Find the Length of the Longest Common Prefix — Medium
// https://leetcode.com/problems/find-the-length-of-the-longest-common-prefix/
// Submission 2206395099 — Accepted, Rust
//
// My thinking: same idea as the Python version — collect every
// prefix of every number in arr2 into a set, then for each number
// in arr1 walk its prefixes from longest to shortest and keep the
// first one that is in the set.
use std::collections::HashSet;

impl Solution {
    pub fn longest_common_prefix(arr1: Vec<i32>, arr2: Vec<i32>) -> i32 {
        let mut prefs = HashSet::new();
        for y in arr2 {
            let mut v = y;
            while v > 0 {
                prefs.insert(v);
                v /= 10;
            }
        }
        let mut ans = 0;
        for x in arr1 {
            let mut v = x;
            while v > 0 {
                if prefs.contains(&v) {
                    let mut d = 0;
                    let mut t = v;
                    while t > 0 {
                        d += 1;
                        t /= 10;
                    }
                    ans = ans.max(d);
                    break;
                }
                v /= 10;
            }
        }
        ans
    }
}
