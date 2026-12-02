// LeetCode 3649. Number of Perfect Pairs — Medium
// https://leetcode.com/problems/number-of-perfect-pairs/
// Submission 2208026503 — Accepted, Rust (812/812)
//
// My thinking: same idea as the Python version — for a pair
// a, b the two conditions are equivalent, after ordering by
// absolute value, to the larger absolute value being at most
// twice the smaller one. (With x = min(|a|,|b|) and y =
// max(|a|,|b|), the conditions say y - x <= x and y + x >= y,
// and the binding one is y <= 2x; the signs never matter.)
// So I sort the absolute values and, for each left index i,
// advance a right pointer j while a[j] <= 2 * a[i]: every
// index strictly between i and j pairs perfectly with i,
// adding j - i - 1 pairs. Values are i64 because |a| and
// 2 * |a| can reach 2e9. O(n log n) time, O(n) extra space.
impl Solution {
    pub fn perfect_pairs(nums: Vec<i32>) -> i64 {
        let mut a: Vec<i64> = nums.iter().map(|&x| (x as i64).abs()).collect();
        a.sort_unstable();
        let n = a.len();
        let mut ans: i64 = 0;
        let mut j = 0usize;
        for i in 0..n {
            if j < i + 1 {
                j = i + 1;
            }
            while j < n && a[j] <= 2 * a[i] {
                j += 1;
            }
            ans += (j - i - 1) as i64;
        }
        ans
    }
}
