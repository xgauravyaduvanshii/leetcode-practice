// LeetCode 3685. Subsequence Sum After Capping Elements — Medium
// https://leetcode.com/problems/subsequence-sum-after-capping-elements/
// Submission 2208112117 — Accepted, Go (794/794)
//
// My thinking: same idea as the Python version — for a cap x,
// every element larger than x contributes exactly x, and
// every element at most x contributes its own value. So if t
// is the number of elements larger than x, the question is
// whether k can be written as m * x plus a subset sum of the
// small elements, for some m between 0 and t. I sweep x from
// 1 to n, keeping a boolean array of the subset sums
// achievable with the elements seen so far (those with value
// at most x); each time x grows, the elements equal to x join
// the DP with a backwards update so each element is used at
// most once. Then answer[x - 1] is true exactly when some m
// in 0..min(t, k / x) makes k - m * x an achievable subset
// sum, and m is bounded by k / x because m * x cannot exceed
// k. O(n * k) time, O(k) extra space.
func subsequenceSumAfterCapping(nums []int, k int) []bool {
	n := len(nums)
	counts := make([]int, n+1)
	for _, v := range nums {
		counts[v]++
	}
	reachable := make([]bool, k+1)
	reachable[0] = true
	answer := make([]bool, n)
	small := 0
	for x := 1; x <= n; x++ {
		for c := 0; c < counts[x]; c++ {
			for s := k; s >= x; s-- {
				if reachable[s-x] {
					reachable[s] = true
				}
			}
			small++
		}
		t := n - small
		maxM := t
		if k/x < maxM {
			maxM = k / x
		}
		for m := 0; m <= maxM; m++ {
			if reachable[k-m*x] {
				answer[x-1] = true
				break
			}
		}
	}
	return answer
}
