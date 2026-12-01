// LeetCode 3418. Maximum Amount of Money Robot Can Earn — Medium
// https://leetcode.com/problems/maximum-amount-of-money-robot-can-earn/
// Submission 2207329957 — Accepted, Rust

// My thinking: the robot only moves right or down, so the best profit
// on reaching a cell depends only on the best profits of the cell above
// and the cell to the left — plus how many of the two neutralizations
// have been used so far. I keep a DP over (cell, neutralizations used):
// a non-negative cell just adds its coins, while a robber cell offers
// two choices, pay the loss, or spend one neutralization (when one is
// left) and take 0 from that cell instead. Only two rows are needed
// because each row looks only at the row above and the cell to its
// left. The answer is the best of the three neutralization counts at
// the bottom-right cell.
impl Solution {
    pub fn maximum_amount(coins: Vec<Vec<i32>>) -> i32 {
        const NEG: i32 = -1_000_000_000;
        let m = coins.len();
        let n = coins[0].len();
        let mut prev = vec![[NEG; 3]; n];
        for i in 0..m {
            let mut cur = vec![[NEG; 3]; n];
            for j in 0..n {
                let v = coins[i][j];
                for t in 0..3 {
                    let mut best = NEG;
                    if i == 0 && j == 0 {
                        best = 0;
                    } else {
                        if i > 0 {
                            best = best.max(prev[j][t]);
                        }
                        if j > 0 {
                            best = best.max(cur[j - 1][t]);
                        }
                    }
                    if best == NEG {
                        continue;
                    }
                    if v >= 0 {
                        cur[j][t] = best + v;
                    } else {
                        // Pay the robber.
                        cur[j][t] = best + v;
                        // Or neutralize this robber, using one charge.
                        if t > 0 {
                            let mut best2 = NEG;
                            if i == 0 && j == 0 {
                                best2 = 0;
                            } else {
                                if i > 0 {
                                    best2 = best2.max(prev[j][t - 1]);
                                }
                                if j > 0 {
                                    best2 = best2.max(cur[j - 1][t - 1]);
                                }
                            }
                            if best2 != NEG {
                                cur[j][t] = cur[j][t].max(best2);
                            }
                        }
                    }
                }
            }
            prev = cur;
        }
        *prev[n - 1].iter().max().unwrap()
    }
}
