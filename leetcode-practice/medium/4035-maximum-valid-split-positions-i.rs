// LeetCode 4035. Maximum Valid Split Positions I — Medium
// https://leetcode.com/problems/maximum-valid-split-positions-i/
// Submission 2209309388 — Accepted, Rust
//
// My thinking: a split position is valid when the gcd of the left
// part equals the gcd of the right part. Prefix gcds and suffix
// gcds let me count the valid splits of any array in one linear
// pass. I may remove at most one element, so I score the original
// array and every array made by deleting exactly one element, and
// keep the best score.
impl Solution {
    pub fn max_valid_splits(nums: Vec<i32>) -> i32 {
        fn gcd(mut a: i32, mut b: i32) -> i32 {
            while b != 0 {
                let t = a % b;
                a = b;
                b = t;
            }
            a
        }
        fn score(arr: &[i32]) -> i32 {
            let m = arr.len();
            if m < 2 {
                return 0;
            }
            let mut pref = vec![0; m];
            let mut g = 0;
            for i in 0..m {
                g = gcd(g, arr[i]);
                pref[i] = g;
            }
            let mut suff = vec![0; m];
            let mut g = 0;
            for i in (0..m).rev() {
                g = gcd(g, arr[i]);
                suff[i] = g;
            }
            let mut cnt = 0;
            for i in 0..m - 1 {
                if pref[i] == suff[i + 1] {
                    cnt += 1;
                }
            }
            cnt
        }
        let mut ans = score(&nums);
        let n = nums.len();
        for r in 0..n {
            let mut arr = nums.clone();
            arr.remove(r);
            ans = ans.max(score(&arr));
        }
        ans
    }
}
