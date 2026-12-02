// LeetCode 3576. Transform Array to All Equal Elements — Medium
// https://leetcode.com/problems/transform-array-to-all-equal-elements/
// Submission 2207831192 -- Accepted, Rust (607/607)

impl Solution {
    pub fn can_make_equal(nums: Vec<i32>, k: i32) -> bool {
        // My thinking: same forced left-to-right sweep as the Python
        // version — try target 1 and -1; whenever position i is not
        // the target, flip (i, i+1), because no later operation can
        // still change position i. The last element decides, and
        // using at most k flips is enough (flipping one index twice
        // cancels out, so fewer than k flips is fine).
        for target in [1, -1] {
            let mut a = nums.clone();
            let mut ops = 0;
            for i in 0..a.len().saturating_sub(1) {
                if a[i] != target {
                    a[i] = -a[i];
                    a[i + 1] = -a[i + 1];
                    ops += 1;
                }
            }
            if a[a.len() - 1] == target && ops <= k {
                return true;
            }
        }
        false
    }
}
