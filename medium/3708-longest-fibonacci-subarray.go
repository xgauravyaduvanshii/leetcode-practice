// LeetCode 3708. Longest Fibonacci Subarray — Medium
// https://leetcode.com/problems/longest-fibonacci-subarray/
// Submission 2208190499 — Accepted, Go (882/882)
//
// My thinking: same idea as the Python version — a subarray
// is Fibonacci exactly when every element from the third
// onward equals the sum of the two before it, and every
// subarray of length 1 or 2 is Fibonacci by definition. So
// I walk the array once, keeping the length of the Fibonacci
// run ending at the current index: it starts at 2, grows by
// one whenever nums[i] == nums[i-1] + nums[i-2], and resets
// to 2 the moment that equality fails. The answer is the
// largest run length I ever see. O(n) time, O(1) extra
// space.
func longestSubarray(nums []int) int {
	best := 2
	current := 2
	for i := 2; i < len(nums); i++ {
		if nums[i] == nums[i-1]+nums[i-2] {
			current++
		} else {
			current = 2
		}
		if current > best {
			best = current
		}
	}
	return best
}
