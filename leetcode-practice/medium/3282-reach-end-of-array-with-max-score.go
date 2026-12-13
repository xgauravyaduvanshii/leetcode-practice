// LeetCode 3282. Reach End of Array With Max Score — Medium
// https://leetcode.com/problems/reach-end-of-array-with-max-score/
// Submission 2206976273 — Accepted, Go
//
// My thinking: same idea as the Python version — a jump scores its
// length times the value I jump from, so I stay on the biggest value
// seen as long as possible: jump to the first index ahead with a
// strictly bigger value, or straight to the end when none exists.

func findMaximumScore(nums []int) int {
    n := len(nums)
    ans := 0
    i := 0
    for i < n-1 {
        j := i + 1
        for j < n && nums[j] <= nums[i] {
            j++
        }
        if j == n {
            j = n - 1
        }
        ans += (j - i) * nums[i]
        i = j
    }
    return ans
}
