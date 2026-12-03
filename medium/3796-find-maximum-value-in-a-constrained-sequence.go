// LeetCode 3796. Find Maximum Value in a Constrained Sequence — Medium
// https://leetcode.com/problems/find-maximum-value-in-a-constrained-sequence/
// Submission 2208553614 — Accepted, Go (844/844)
//
// My thinking: the tightest upper bound on each position comes from
// three facts: a[0] = 0, each restriction caps its own index, and
// neighbours differ by at most diff[i]. I start every bound at
// infinity (except a[0] = 0), apply the restrictions, then propagate
// the bounds forward (a[i] <= a[i-1] + diff[i-1]) and backward
// (a[i] <= a[i+1] + diff[i]). After both passes every bound is the
// largest value that position can possibly take, so the answer is the
// maximum bound.
func findMaxVal(n int, restrictions [][]int, diff []int) int {
    const INF = int(1e18)
    bound := make([]int, n)
    for i := range bound {
        bound[i] = INF
    }
    bound[0] = 0
    for _, r := range restrictions {
        if r[1] < bound[r[0]] {
            bound[r[0]] = r[1]
        }
    }
    for i := 1; i < n; i++ {
        if bound[i-1]+diff[i-1] < bound[i] {
            bound[i] = bound[i-1] + diff[i-1]
        }
    }
    for i := n - 2; i >= 0; i-- {
        if bound[i+1]+diff[i] < bound[i] {
            bound[i] = bound[i+1] + diff[i]
        }
    }
    ans := 0
    for _, v := range bound {
        if v > ans {
            ans = v
        }
    }
    return ans
}
