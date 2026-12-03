// LeetCode 3942. Minimum Operations to Sort a Permutation — Medium
// https://leetcode.com/problems/minimum-operations-to-sort-a-permutation/
// Submission 2208919613 — Accepted, Go (1001/1001 testcases)
//
// My thinking: same idea as the Python version — rotating left and
// reversing the whole array are the only moves, so the sorted array
// is only reachable from two families of starting arrays. First,
// rotations of the increasing order: if 0 sits at index i, rotating
// left i times sorts the array, and the reverse-rotate-reverse
// detour (reverse, rotate left n - i times, reverse) does the same
// thing in 2 + (n - i) moves, so I take the smaller of the two.
// Second, rotations of the decreasing order: if n - 1 sits at
// index j, rotating left j times and then reversing sorts the array
// in j + 1 moves, and reversing first and then rotating left n - j
// times also sorts it in 1 + (n - j) moves, so I take the smaller
// of the two. If the array belongs to neither family it can never
// be sorted, so I return -1.

func minOperations(nums []int) int {
	n := len(nums)
	answer := -1

	// Family 1: nums is a rotation of [0, 1, ..., n - 1].
	i := 0
	for nums[i] != 0 {
		i++
	}
	rotated := true
	for t := 0; t < n; t++ {
		if nums[(i+t)%n] != t {
			rotated = false
			break
		}
	}
	if rotated {
		cost := i
		if alt := 2 + (n-i)%n; alt < cost {
			cost = alt
		}
		answer = cost
	}

	// Family 2: nums is a rotation of [n - 1, ..., 1, 0].
	j := 0
	for nums[j] != n-1 {
		j++
	}
	reversed := true
	for t := 0; t < n; t++ {
		if nums[(j+t)%n] != n-1-t {
			reversed = false
			break
		}
	}
	if reversed {
		cost := 1 + j
		if alt := 1 + (n-j)%n; alt < cost {
			cost = alt
		}
		if answer == -1 || cost < answer {
			answer = cost
		}
	}

	return answer
}
