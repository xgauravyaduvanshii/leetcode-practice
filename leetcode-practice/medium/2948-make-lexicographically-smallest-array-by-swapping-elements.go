// LeetCode 2948. Make Lexicographically Smallest Array by Swapping Elements — Medium
// https://leetcode.com/problems/make-lexicographically-smallest-array-by-swapping-elements/
// Submission 2206131071 — Accepted, Go
//
// My thinking: same idea as the Python version — sort the values
// with their indices, split them into groups where neighbouring
// sorted values differ by at most limit, then place each group's
// smallest values on its smallest indices.
import "sort"

func lexicographicallySmallestArray(nums []int, limit int) []int {
    n := len(nums)
    type pair struct {
        v   int
        idx int
    }
    pairs := make([]pair, n)
    for i, v := range nums {
        pairs[i] = pair{v, i}
    }
    sort.Slice(pairs, func(a, b int) bool { return pairs[a].v < pairs[b].v })
    res := make([]int, n)
    i := 0
    for i < n {
        j := i
        for j+1 < n && pairs[j+1].v-pairs[j].v <= limit {
            j++
        }
        indices := make([]int, 0, j-i+1)
        for k := i; k <= j; k++ {
            indices = append(indices, pairs[k].idx)
        }
        sort.Ints(indices)
        for t, idx := range indices {
            res[idx] = pairs[i+t].v
        }
        i = j + 1
    }
    return res
}
