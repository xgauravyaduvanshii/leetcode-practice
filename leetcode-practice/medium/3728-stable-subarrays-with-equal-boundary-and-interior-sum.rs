// LeetCode 3728. Stable Subarrays With Equal Boundary and Interior Sum — Medium
// https://leetcode.com/problems/stable-subarrays-with-equal-boundary-and-interior-sum/
// Submission 2208209985 — Accepted, Rust (753/753)
//
// My thinking: same idea as the Python version — with prefix
// sums pref, a subarray [l, r] of length at least 3 is stable
// exactly when capacity[l] = capacity[r] and pref[l + 1] =
// pref[r] - capacity[r]. I scan r from 2 upward, inserting
// l = r - 2 keyed by (capacity[l], pref[l + 1]) into a hash
// map, and the stable subarrays ending at r are the count
// stored under (capacity[r], pref[r] - capacity[r]). Values
// reach 10^9 over 10^5 elements, so prefix sums and counts
// are i64. O(n) time, O(n) extra space.
impl Solution {
    pub fn count_stable_subarrays(capacity: Vec<i32>) -> i64 {
        let n = capacity.len();
        let mut pref = vec![0i64; n + 1];
        for i in 0..n {
            pref[i + 1] = pref[i] + capacity[i] as i64;
        }
        let mut seen: std::collections::HashMap<(i64, i64), i64> =
            std::collections::HashMap::new();
        let mut ans: i64 = 0;
        for r in 2..n {
            let l = r - 2;
            *seen.entry((capacity[l] as i64, pref[l + 1])).or_insert(0) += 1;
            ans += seen
                .get(&(capacity[r] as i64, pref[r] - capacity[r] as i64))
                .copied()
                .unwrap_or(0);
        }
        ans
    }
}
