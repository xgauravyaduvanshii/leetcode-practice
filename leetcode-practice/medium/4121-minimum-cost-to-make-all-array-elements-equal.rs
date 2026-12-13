// LeetCode 4121. Minimum Cost to Make All Array Elements Equal — Medium
// https://leetcode.com/problems/minimum-cost-to-make-all-array-elements-equal/
// Submission 2209519988 — Accepted, Rust
//
// My thinking: same idea as the Python version — making everything
// equal to the value v of one maximal run costs (n - run length) * v:
// a prefix operation from the run's first index spreads v left and a
// suffix operation from its last index spreads v right, each element
// outside the run being overwritten once at cost v. A run that is a
// single element at index 0 or at index n - 1 cannot spread at all,
// since no operation may be centred there, so those runs are skipped.
// I take the cheapest usable run.
impl Solution {
    pub fn min_cost(nums: Vec<i32>) -> i64 {
        let n = nums.len();
        let mut ans: i64 = i64::MAX;
        let mut i = 0usize;
        while i < n {
            let mut j = i;
            while j + 1 < n && nums[j + 1] == nums[i] {
                j += 1;
            }
            if !(j == 0 || i == n - 1) {
                let len = (j - i + 1) as i64;
                let cand = (n as i64 - len) * nums[i] as i64;
                ans = ans.min(cand);
            }
            i = j + 1;
        }
        if ans == i64::MAX { 0 } else { ans }
    }
}
