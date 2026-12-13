// LeetCode 3224. Minimum Array Changes to Make Differences Equal — Medium
// https://leetcode.com/problems/minimum-array-changes-to-make-differences-equal/
// Submission 2206821101 — Accepted, Go
//
// My thinking: same idea as the Python version — for each mirrored
// pair the cost for a target difference x is 0 at the current
// difference, 1 while x is reachable by changing one side, else
// 2. A difference array over x = 0..k accumulates the 1-change
// ranges; subtracting the exact-difference counts gives the cost
// per x, and the minimum wins.

func minChanges(nums []int, k int) int {
    n := len(nums)
    m := n / 2
    cnt0 := make([]int, k+1)
    diff := make([]int, k+2)
    for i := 0; i < m; i++ {
        a := nums[i]
        b := nums[n-1-i]
        lo := a
        if b < lo {
            lo = b
        }
        hi := a
        if b > hi {
            hi = b
        }
        d := hi - lo
        cnt0[d]++
        t := hi
        if k-lo > t {
            t = k - lo
        }
        diff[0]++
        if t+1 <= k {
            diff[t+1]--
        }
    }
    ans := 2 * m
    cur := 0
    for x := 0; x <= k; x++ {
        cur += diff[x]
        cost := 2*m - cur - cnt0[x]
        if cost < ans {
            ans = cost
        }
    }
    return ans
}
