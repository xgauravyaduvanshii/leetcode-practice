// LeetCode 3468. Find the Number of Copy Arrays — Medium
// https://leetcode.com/problems/find-the-number-of-copy-arrays/
// Submission 2207438246 — Accepted, Rust
//
// My thinking: a copy array must keep every step of the original, so
// copy[i] - copy[i-1] equals original[i] - original[i-1] for every i.
// That pins the whole copy down to a single shift: copy[i] =
// original[i] + d for one constant d. The bounds then say u[i] <=
// original[i] + d <= v[i], which is the same as d lying in
// [u[i] - original[i], v[i] - original[i]] for each i. Intersecting
// all those intervals leaves one interval [lo, hi] of shifts that
// work, and every integer in it gives a different valid copy. If lo is
// past hi, no shift works and the answer is 0. The differences fit in
// 64 bits, so I intersect in i64 and only narrow back to i32 at the
// end.

impl Solution {
    pub fn count_arrays(original: Vec<i32>, bounds: Vec<Vec<i32>>) -> i32 {
        let mut lo: i64 = i64::MIN;
        let mut hi: i64 = i64::MAX;
        for (i, &o) in original.iter().enumerate() {
            let u = bounds[i][0] as i64;
            let v = bounds[i][1] as i64;
            lo = lo.max(u - o as i64);
            hi = hi.min(v - o as i64);
        }
        if hi < lo {
            0
        } else {
            (hi - lo + 1) as i32
        }
    }
}
