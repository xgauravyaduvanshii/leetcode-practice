// LeetCode 3413. Maximum Coins From K Consecutive Bags — Medium
// https://leetcode.com/problems/maximum-coins-from-k-consecutive-bags/
// Submission 2207324488 — Accepted, Go

// My thinking: the segments never overlap, so after sorting them by
// their left end I prefix-sum each segment's total coins. Any window of
// k consecutive bags can be slid until one of its ends touches a segment
// boundary without losing coins (bags sliding out on one side are empty
// gaps, bags sliding in on the other side only add coins), so the best
// window is always anchored either at some segment's left end or at
// some segment's right end. For each anchor I binary-search the far
// segment the window reaches, take the prefix-sum difference, and trim
// the part of that far segment that sticks out past the window's edge.
import "sort"

func maximumCoins(coins [][]int, k int) int64 {
    sort.Slice(coins, func(i, j int) bool { return coins[i][0] < coins[j][0] })
    n := len(coins)
    pref := make([]int64, n+1)
    starts := make([]int, n)
    ends := make([]int, n)
    for i, c := range coins {
        pref[i+1] = pref[i] + int64(c[1]-c[0]+1)*int64(c[2])
        starts[i] = c[0]
        ends[i] = c[1]
    }
    var ans int64
    for i := 0; i < n; i++ {
        // Window of k bags starting at coins[i][0].
        end := coins[i][0] + k - 1
        j := sort.Search(n, func(x int) bool { return starts[x] > end }) - 1
        total := pref[j+1] - pref[i]
        if coins[j][1] > end {
            total -= int64(coins[j][1]-end) * int64(coins[j][2])
        }
        if total > ans {
            ans = total
        }
        // Window of k bags ending at coins[i][1].
        start := coins[i][1] - k + 1
        j = sort.Search(n, func(x int) bool { return ends[x] >= start })
        total = pref[i+1] - pref[j]
        if coins[j][0] < start {
            total -= int64(start-coins[j][0]) * int64(coins[j][2])
        }
        if total > ans {
            ans = total
        }
    }
    return ans
}
