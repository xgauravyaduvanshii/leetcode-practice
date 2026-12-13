// LeetCode 2834. Find the Minimum Possible Sum of a Beautiful Array — Medium
// https://leetcode.com/problems/find-the-minimum-possible-sum-of-a-beautiful-array/
// Submission 2205343986 — Accepted, Rust
//
// My thinking: same idea as the Python version — the
// 1..target/2 then target, target+1, ... construction, both
// parts summed as arithmetic series. The sums are computed
// in i64 and cast to i32 only after taking the modulo.
impl Solution {
    pub fn minimum_possible_sum(n: i32, target: i32) -> i32 {
        let n = n as i64;
        let target = target as i64;
        let take = n.min(target / 2);
        let mut total = take * (take + 1) / 2;
        let rest = n - take;
        total += rest * target + rest * (rest - 1) / 2;
        (total % 1_000_000_007) as i32
    }
}
