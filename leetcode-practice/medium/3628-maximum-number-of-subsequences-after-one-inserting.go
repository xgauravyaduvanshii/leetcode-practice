// LeetCode 3628. Maximum Number of Subsequences After One Inserting — Medium
// https://leetcode.com/problems/maximum-number-of-subsequences-after-one-inserting/
// Submission 2207991850 — Accepted, Go (1023/1023)
//
// My thinking: same idea as the Python version — count the "LCT"
// subsequences already present, then find the best single letter
// to insert and where. A left-to-right pass records, for every
// split position, how many L's and how many "LC" subsequences sit
// before it; a right-to-left pass records how many T's and how
// many "CT" subsequences sit after it. Inserting an L gains the
// "CT" subsequences after the split, inserting a C gains (L's
// before) x (T's after), and inserting a T gains the "LC"
// subsequences before it. The answer is the original count plus
// the largest of those three gains over all split positions.
// Counts reach C(1e5, 3), so everything is int64. O(n) time,
// O(n) extra space for the prefix/suffix counts.
func numOfSubsequences(s string) int64 {
	n := len(s)
	// prefixL[i] = L's in s[:i]; prefixLC[i] = "LC" subsequences in s[:i].
	prefixL := make([]int64, n+1)
	prefixLC := make([]int64, n+1)
	for i := 0; i < n; i++ {
		prefixL[i+1] = prefixL[i]
		prefixLC[i+1] = prefixLC[i]
		if s[i] == 'L' {
			prefixL[i+1]++
		} else if s[i] == 'C' {
			prefixLC[i+1] += prefixL[i]
		}
	}
	// suffixT[i] = T's in s[i:]; suffixCT[i] = "CT" subsequences in s[i:].
	suffixT := make([]int64, n+1)
	suffixCT := make([]int64, n+1)
	for i := n - 1; i >= 0; i-- {
		suffixT[i] = suffixT[i+1]
		suffixCT[i] = suffixCT[i+1]
		if s[i] == 'T' {
			suffixT[i]++
		} else if s[i] == 'C' {
			suffixCT[i] += suffixT[i+1]
		}
	}
	// Base count of "LCT" subsequences in the original string.
	var base, lCount, lcCount int64
	for i := 0; i < n; i++ {
		if s[i] == 'L' {
			lCount++
		} else if s[i] == 'C' {
			lcCount += lCount
		} else if s[i] == 'T' {
			base += lcCount
		}
	}
	// Best single insertion over every split position.
	var bestGain int64
	for i := 0; i <= n; i++ {
		gain := suffixCT[i]
		if v := prefixL[i] * suffixT[i]; v > gain {
			gain = v
		}
		if prefixLC[i] > gain {
			gain = prefixLC[i]
		}
		if gain > bestGain {
			bestGain = gain
		}
	}
	return base + bestGain
}
