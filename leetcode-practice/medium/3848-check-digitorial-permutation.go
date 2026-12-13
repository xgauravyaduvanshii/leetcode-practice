// LeetCode 3848. Check Digitorial Permutation — Medium
// https://leetcode.com/problems/check-digitorial-permutation/
// Submission 2208730773 — Accepted, Go (1999/1999)
//
// My thinking: rearranging the digits never changes the sum of the
// factorials of the digits, so every permutation of n has the same
// digit-factorial sum S. A permutation can be digitorial only when
// the number it forms equals S — and since S is fixed, that happens
// exactly when the digits of S are the same multiset as the digits
// of n. So I compute S, sort the digits of S and of n, and compare
// them. Sorting the digits also handles the no-leading-zero rule:
// S written out as a number never starts with zero, so if its
// digits match n's digits, that arrangement of n's digits is a
// valid permutation equal to S.
func isDigitorialPermutation(n int) bool {
	fact := [10]int{1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880}
	total := 0
	digits := []int{}
	for x := n; x > 0; x /= 10 {
		d := x % 10
		total += fact[d]
		digits = append(digits, d)
	}
	if n == 0 {
		digits = append(digits, 0)
		total = fact[0]
	}
	totalDigits := []int{}
	for x := total; x > 0; x /= 10 {
		totalDigits = append(totalDigits, x%10)
	}
	if total == 0 {
		totalDigits = append(totalDigits, 0)
	}
	if len(digits) != len(totalDigits) {
		return false
	}
	count := [10]int{}
	for _, d := range digits {
		count[d]++
	}
	for _, d := range totalDigits {
		count[d]--
	}
	for _, c := range count {
		if c != 0 {
			return false
		}
	}
	return true
}
