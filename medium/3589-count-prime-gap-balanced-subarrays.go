// LeetCode 3589. Count Prime-Gap Balanced Subarrays — Medium
// https://leetcode.com/problems/count-prime-gap-balanced-subarrays/
// Submission 2207848316 — Accepted, Go (965/965)
//
// My thinking: same idea as the Python version — only the primes
// inside a subarray matter, so I sieve the primes up to max(nums)
// and list their positions. A subarray is fixed by the first and
// last prime it contains, say primes a..b in that list: it is
// balanced when it holds at least two primes and max - min of
// those primes is at most k. I slide a window over the prime list
// with two monotone deques (one tracking the max prime, one the
// min) so the window always holds the widest valid run ending at
// b. For that b, the right end of the subarray can be anywhere
// from pos[b] up to just before the next prime, and the left end
// can start anywhere from just after the prime before a up to
// pos[a] — and summing those left choices over every valid a
// telescopes to pos[b-1] - pos[left-1]. Multiplying the right
// choices by the telescoped left choices counts every valid
// subarray exactly once.
func primeSubarray(nums []int, k int) int {
	limit := 0
	for _, v := range nums {
		if v > limit {
			limit = v
		}
	}
	if limit < 2 {
		return 0
	}
	isPrime := make([]bool, limit+1)
	for i := 2; i <= limit; i++ {
		isPrime[i] = true
	}
	for p := 2; p*p <= limit; p++ {
		if isPrime[p] {
			for q := p * p; q <= limit; q += p {
				isPrime[q] = false
			}
		}
	}
	var pos []int
	for i, v := range nums {
		if v >= 2 && isPrime[v] {
			pos = append(pos, i)
		}
	}
	m := len(pos)
	if m < 2 {
		return 0
	}
	vals := make([]int, m)
	for i, p := range pos {
		vals[i] = nums[p]
	}
	n := len(nums)
	maxD := make([]int, 0, m) // decreasing prime values, front is the window max
	minD := make([]int, 0, m) // increasing prime values, front is the window min
	ans := 0
	left := 0 // first prime index of the current valid window
	for b := 0; b < m; b++ {
		for len(maxD) > 0 && vals[maxD[len(maxD)-1]] <= vals[b] {
			maxD = maxD[:len(maxD)-1]
		}
		maxD = append(maxD, b)
		for len(minD) > 0 && vals[minD[len(minD)-1]] >= vals[b] {
			minD = minD[:len(minD)-1]
		}
		minD = append(minD, b)
		for vals[maxD[0]]-vals[minD[0]] > k {
			if maxD[0] == left {
				maxD = maxD[1:]
			}
			if minD[0] == left {
				minD = minD[1:]
			}
			left++
		}
		if b-left+1 >= 2 {
			rightChoices := n - pos[b]
			if b+1 < m {
				rightChoices = pos[b+1] - pos[b]
			}
			// Left choices summed over a in [left, b-1] telescope:
			// sum (pos[a] - pos[a-1]) = pos[b-1] - pos[left-1].
			leftChoices := pos[b-1] + 1
			if left > 0 {
				leftChoices = pos[b-1] - pos[left-1]
			}
			ans += rightChoices * leftChoices
		}
	}
	return ans
}
