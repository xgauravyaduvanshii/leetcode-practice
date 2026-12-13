// LeetCode 3780. Maximum Sum of Three Numbers Divisible by Three — Medium
// https://leetcode.com/problems/maximum-sum-of-three-numbers-divisible-by-three/
// Submission 2208531759 — Accepted, Rust (1037/1037)
//
// My thinking: a sum of three numbers is divisible by 3 exactly when
// their remainders mod 3 are either all equal (0+0+0, 1+1+1, 2+2+2)
// or one of each (0+1+2). So I group the numbers by remainder and keep
// the biggest ones in each group. The best same-remainder triplet is
// the three largest of that group; the best mixed triplet is the
// largest of each group. I take the max of the candidates that exist,
// and 0 if none do.
impl Solution {
    pub fn maximum_sum(nums: Vec<i32>) -> i32 {
        let mut groups: Vec<Vec<i32>> = vec![vec![], vec![], vec![]];
        for x in nums {
            let r = ((x % 3) + 3) % 3;
            groups[r as usize].push(x);
        }
        for g in groups.iter_mut() {
            g.sort_by(|a, b| b.cmp(a));
        }
        let mut ans = 0;
        for r in 0..3 {
            if groups[r].len() >= 3 {
                ans = ans.max(groups[r][0] + groups[r][1] + groups[r][2]);
            }
        }
        if !groups[0].is_empty() && !groups[1].is_empty() && !groups[2].is_empty() {
            ans = ans.max(groups[0][0] + groups[1][0] + groups[2][0]);
        }
        ans
    }
}
