// LeetCode 3727. Maximum Alternating Sum of Squares — Medium
// https://leetcode.com/problems/maximum-alternating-sum-of-squares/
// Submission 2208205835 — Accepted, Go (691/691)
//
// My thinking: same idea as the Python version — only the
// squares matter, so I square every element and sort the
// squares in descending order. The even positions (0, 2, 4,
// ...) get a plus sign and the odd positions a minus sign,
// and there are ceil(n / 2) even positions, so adding the
// largest ceil(n / 2) squares and subtracting the rest is
// optimal. Squares reach (4 * 10^4)^2 and there are up to
// 10^5 of them, so the total is int64. O(n log n) time,
// O(n) extra space.
func maxAlternatingSum(nums []int) int64 {
	squares := make([]int64, len(nums))
	for i, x := range nums {
		squares[i] = int64(x) * int64(x)
	}
	sort.Slice(squares, func(i, j int) bool { return squares[i] > squares[j] })
	var total int64
	for i, sq := range squares {
		if i%2 == 0 {
			total += sq
		} else {
			total -= sq
		}
	}
	return total
}
