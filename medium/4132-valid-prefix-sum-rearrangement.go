// LeetCode 4132. Valid Prefix Sum Rearrangement — Medium
// https://leetcode.com/problems/valid-prefix-sum-rearrangement/
// Submission 2211120446 — Accepted, Go (774/774 testcases)
//
// My thinking: if the whole array already sums to k there is no valid
// rearrangement. Otherwise I sort ascending and look for the first
// prefix that sums to k. If none exists the sorted order already works.
// If one exists I swap that element with the last element so the
// running total changes at that point; when the two are equal I swap
// the first element with the last instead, and if even that cannot
// change anything the answer is impossible.
import "sort"

func rearrangeArray(nums []int, k int64) []int {
    sort.Ints(nums)
    var total int64
    for _, v := range nums {
        total += int64(v)
    }
    if total == k {
        return []int{}
    }
    var pre int64
    for i, v := range nums {
        pre += int64(v)
        if pre == k {
            last := len(nums) - 1
            if nums[i] != nums[last] {
                nums[i], nums[last] = nums[last], nums[i]
            } else if nums[0] < nums[i] {
                nums[0], nums[last] = nums[last], nums[0]
            } else {
                return []int{}
            }
            break
        }
    }
    return nums
}
