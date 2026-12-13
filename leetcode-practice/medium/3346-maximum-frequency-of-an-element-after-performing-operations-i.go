// LeetCode 3346. Maximum Frequency of an Element After Performing Operations I — Medium
// https://leetcode.com/problems/maximum-frequency-of-an-element-after-performing-operations-i/
// Submission 2207130733 — Accepted, Go
//
// My thinking: same idea as the Python version — after sorting, I pick
// a target value t and ask which elements can be turned into t: exactly
// those inside [t - k, t + k]. Elements already equal to t cost nothing,
// every other element in the window costs one operation, and I have
// numOperations of those to spend, so t can reach a frequency of
// (already equal) + min(numOperations, in-window but not equal). The
// window count only changes when t - k or t + k passes an element, and
// the already-equal count only changes at an element, so the best target
// is always one of nums[i], nums[i] - k or nums[i] + k. I check all of
// those with binary search, which is O(n log n).

import "sort"

func maxFrequency(nums []int, k int, numOperations int) int {
    sort.Ints(nums)
    candidates := make(map[int]bool)
    for _, x := range nums {
        candidates[x] = true
        candidates[x-k] = true
        candidates[x+k] = true
    }
    ans := 0
    for t := range candidates {
        lo := sort.Search(len(nums), func(i int) bool { return nums[i] >= t-k })
        hi := sort.Search(len(nums), func(i int) bool { return nums[i] > t+k })
        eqLo := sort.Search(len(nums), func(i int) bool { return nums[i] >= t })
        eqHi := sort.Search(len(nums), func(i int) bool { return nums[i] > t })
        equal := eqHi - eqLo
        extra := (hi - lo) - equal
        if extra > numOperations {
            extra = numOperations
        }
        if equal+extra > ans {
            ans = equal + extra
        }
    }
    return ans
}
