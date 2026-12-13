// LeetCode 2971. Find Polygon With the Largest Perimeter — Medium
// https://leetcode.com/problems/find-polygon-with-the-largest-perimeter/
// Submission 2206244535 — Accepted, Go
//
// My thinking: same idea as the Python version — after sorting, any
// polygon's sides are some prefix of the sorted array ending at its
// longest side, and it is valid exactly when the sum of all the
// shorter sides is bigger than that longest side. I walk the sorted
// array keeping a running prefix sum, and every time the prefix beats
// the current side I record a new best perimeter; the last one
// recorded is the largest, since the sides only grow. Sums use
// int64 because the total can exceed 32 bits.
import "sort"

func largestPerimeter(nums []int) int64 {
    sort.Ints(nums)
    var prefix int64
    var ans int64 = -1
    for i, x := range nums {
        if i >= 2 && prefix > int64(x) {
            ans = prefix + int64(x)
        }
        prefix += int64(x)
    }
    return ans
}
