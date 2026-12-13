// LeetCode 3867. Sum of GCD of Formed Pairs — Medium
// https://leetcode.com/problems/sum-of-gcd-of-formed-pairs/
// Submission 2208820249 — Accepted, Go (1012/1012)
//
// My thinking: prefixGcd[i] is gcd(nums[i], the running maximum so far)
// — the maximum only grows, so each entry is the gcd of its element
// with everything before it. After sorting, I pair the smallest with
// the largest, then the next smallest with the next largest, and add
// the gcd of each pair; with an odd length the middle element is simply
// left unpaired and ignored.
import "sort"

func gcdSum(nums []int) int64 {
	prefixGcd := make([]int, len(nums))
	runningMax := 0
	for i, value := range nums {
		runningMax = max(runningMax, value)
		prefixGcd[i] = gcd(value, runningMax)
	}
	sort.Ints(prefixGcd)
	var total int64
	left, right := 0, len(prefixGcd)-1
	for left < right {
		total += int64(gcd(prefixGcd[left], prefixGcd[right]))
		left++
		right--
	}
	return total
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
