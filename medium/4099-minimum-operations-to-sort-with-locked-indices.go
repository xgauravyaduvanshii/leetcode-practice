// LeetCode 4099. Minimum Operations to Sort With Locked Indices — Medium
// https://leetcode.com/problems/minimum-operations-to-sort-with-locked-indices/
// Submission 2209482065 — Accepted, Go
//
// My thinking: same idea as the Python version — sorting by adjacent
// swaps always takes exactly the inversion count of swaps. A locked
// index only matters if something must cross it: it can stay locked
// exactly when it already holds its final value i+1 and every value
// before it is at most i+1 (so nothing needs to cross it either way).
// Every other locked index must be unlocked once. If more such
// indices exist than k allows, sorting is impossible; otherwise the
// answer is inversions + the number of required unlocks.
func minOperations(nums []int, locked []int, k int) int {
    n := len(nums)
    bit := make([]int, n+2)
    bitAdd := func(i, delta int) {
        for i <= n {
            bit[i] += delta
            i += i & -i
        }
    }
    bitSum := func(i int) int {
        s := 0
        for i > 0 {
            s += bit[i]
            i -= i & -i
        }
        return s
    }
    inversions := 0
    for idx, x := range nums {
        inversions += idx - bitSum(x)
        bitAdd(x, 1)
    }
    required := 0
    prefMax := 0
    for i, x := range nums {
        if x > prefMax {
            prefMax = x
        }
        if locked[i] == 1 && !(x == i+1 && prefMax == i+1) {
            required++
        }
    }
    if required > k {
        return -1
    }
    return inversions + required
}
