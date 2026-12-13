// LeetCode 3514. Number of Unique XOR Triplets II — Medium
// https://leetcode.com/problems/number-of-unique-xor-triplets-ii/
// Submission 2207559705 — Accepted, Go (825/825)
//
// My thinking: same idea as the Python version — deduplicate the
// values, build the set of all pairwise XORs, then XOR each of those
// with each distinct value once more and count the results. Values
// are below 2048, so every intermediate XOR is also below 2048 and
// fixed-size [2048]bool arrays work as the sets. The first Go attempt
// (submission 2207559227) used map[int]bool sets and hit Time Limit
// Exceeded at 824/825; the fixed-size arrays are what make it run in
// 99 ms. Only the accepted version is filed here.
func uniqueXorTriplets(nums []int) int {
	seen := [2048]bool{}
	vals := []int{}
	for _, v := range nums {
		if !seen[v] {
			seen[v] = true
			vals = append(vals, v)
		}
	}
	pair := [2048]bool{}
	for _, a := range vals {
		for _, b := range vals {
			pair[a^b] = true
		}
	}
	trip := [2048]bool{}
	for p := 0; p < 2048; p++ {
		if pair[p] {
			for _, c := range vals {
				trip[p^c] = true
			}
		}
	}
	cnt := 0
	for _, t := range trip {
		if t {
			cnt++
		}
	}
	return cnt
}
