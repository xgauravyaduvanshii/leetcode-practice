// LeetCode 3462. Maximum Sum With at Most K Elements — Medium
// https://leetcode.com/problems/maximum-sum-with-at-most-k-elements/
// Submission 2207434390 — Accepted, Go
//
// My thinking: the rows do not interact except through the shared
// budget k and the per-row caps, so each row is independent: from row
// i I want its largest values, and never more than limits[i] of them.
// All values are non-negative, so taking an extra element never hurts
// — I take exactly the best ones I am allowed. I sort each row from
// large to small, keep its top limits[i] values, throw all the kept
// values from every row into one pool, and take the k largest of the
// pool. Their sum is the answer: any feasible pick can be swapped, row
// by row, for the row's largest values without losing sum, and the
// pool's k largest are the best k values any feasible pick could hold.
// The sum can exceed 32 bits, so it is returned as int64.

import "sort"

func maxSum(grid [][]int, limits []int, k int) int64 {
    var candidates []int
    for i, row := range grid {
        // Sort this row from large to small and keep its top
        // limits[i] values.
        sorted := make([]int, len(row))
        copy(sorted, row)
        sort.Slice(sorted, func(a, b int) bool { return sorted[a] > sorted[b] })
        take := limits[i]
        if take > len(sorted) {
            take = len(sorted)
        }
        candidates = append(candidates, sorted[:take]...)
    }
    sort.Slice(candidates, func(a, b int) bool { return candidates[a] > candidates[b] })
    if k > len(candidates) {
        k = len(candidates)
    }
    var total int64
    for _, v := range candidates[:k] {
        total += int64(v)
    }
    return total
}
