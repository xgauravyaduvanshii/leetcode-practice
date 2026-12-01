// LeetCode 3488. Closest Equal Element Queries — Medium
// https://leetcode.com/problems/closest-equal-element-queries/
// Submission 2207463740 — Accepted, Go

// My thinking: the answer for an index depends only on the other
// indices holding the same value, and the array is circular, so I
// group indices by value first. Inside one group the indices are
// already in increasing order, and on a circle each index's nearest
// equal neighbour is simply the previous or the next index in that
// group, wrapping around at the ends — distances taken modulo n so
// the wrap-around steps count correctly. A group of one has no
// neighbour, so its answer is -1. Each query is then a lookup.
func solveQueries(nums []int, queries []int) []int {
    n := len(nums)
    pos := make(map[int][]int)
    for i, v := range nums {
        pos[v] = append(pos[v], i)
    }
    best := make([]int, n)
    for _, idxs := range pos {
        if len(idxs) == 1 {
            best[idxs[0]] = -1
            continue
        }
        m := len(idxs)
        for t, idx := range idxs {
            prevIdx := idxs[(t+m-1)%m]
            nextIdx := idxs[(t+1)%m]
            dPrev := idx - prevIdx
            if dPrev < 0 {
                dPrev += n
            }
            dNext := nextIdx - idx
            if dNext < 0 {
                dNext += n
            }
            if dPrev < dNext {
                best[idx] = dPrev
            } else {
                best[idx] = dNext
            }
        }
    }
    ans := make([]int, len(queries))
    for i, q := range queries {
        ans[i] = best[q]
    }
    return ans
}
