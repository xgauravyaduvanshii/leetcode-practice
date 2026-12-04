// LeetCode 4040. Minimum Operations to Form Subset Sum I — Medium
// https://leetcode.com/problems/minimum-operations-to-form-subset-sum-i/
// Submission 2209316736 — Accepted, Swift
//
// My thinking: each element may be doubled any number of times and
// then halved any number of times (all multiplications must come
// before the divisions), so for one element I list every value it
// can reach together with the cheapest operation count for that
// value: doublings while the value stays within `sum`, then
// halvings down to 1. With those per-element options the problem
// becomes a 0/1 knapsack over the target sum: dp[s] is the minimum
// operations to reach sum s using the elements seen so far, and
// each element either stays unused or contributes one of its
// reachable values at its cost. If the target stays unreachable
// the answer is -1.
class Solution {
    func minOperations(_ nums: [Int], _ sum: Int) -> Int {
        let INF = 1000000000
        var dp = [Int](repeating: INF, count: sum + 1)
        dp[0] = 0
        for x in nums {
            var opts: [Int: Int] = [:]
            var v = x
            var c = 0
            while v <= sum {
                if c < (opts[v] ?? INF) {
                    opts[v] = c
                }
                v *= 2
                c += 1
            }
            v = x / 2
            c = 1
            while v > 0 {
                if c < (opts[v] ?? INF) {
                    opts[v] = c
                }
                v /= 2
                c += 1
            }
            var ndp = dp
            for s in 0...sum {
                if dp[s] == INF {
                    continue
                }
                for (vv, cc) in opts {
                    if s + vv <= sum && dp[s] + cc < ndp[s + vv] {
                        ndp[s + vv] = dp[s] + cc
                    }
                }
            }
            dp = ndp
        }
        return dp[sum] == INF ? -1 : dp[sum]
    }
}
