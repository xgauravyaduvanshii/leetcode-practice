// LeetCode 3180. Maximum Total Reward Using Operations I — Medium
// https://leetcode.com/problems/maximum-total-reward-using-operations-i/
// Submission 2206755782 — Accepted, Go
//
// My thinking: same idea as the Python version — sort the
// distinct values (here by scanning 1..2000) and run a boolean
// subset-sum DP where a value v only extends totals smaller
// than v; the largest reachable total is the answer.

func maxTotalReward(rewardValues []int) int {
    present := make([]bool, 2001)
    total := 0
    for _, v := range rewardValues {
        if !present[v] {
            present[v] = true
            total += v
        }
    }
    dp := make([]bool, total+1)
    dp[0] = true
    for v := 1; v <= 2000; v++ {
        if !present[v] {
            continue
        }
        for s := v - 1; s >= 0; s-- {
            if dp[s] {
                dp[s+v] = true
            }
        }
    }
    for s := total; s >= 0; s-- {
        if dp[s] {
            return s
        }
    }
    return 0
}
