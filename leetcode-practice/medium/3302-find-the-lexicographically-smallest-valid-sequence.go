// LeetCode 3302. Find the Lexicographically Smallest Valid Sequence — Medium
// https://leetcode.com/problems/find-the-lexicographically-smallest-valid-sequence/
// Submission 2207090723 — Accepted, Go
//
// My thinking: same idea as the Python version — match word2 from the
// right to learn, for every suffix, the latest index it can start at,
// so a suffix is exactly matchable from i exactly when that index is
// at least i. Scanning from the left I take every exact match I meet
// (the smallest index can never hurt), and I spend the one change on a
// mismatch only when the rest still matches exactly afterwards.

func validSequence(word1 string, word2 string) []int {
    n, m := len(word1), len(word2)
    // pos[i] = start of the latest exact match of word2[i:] in word1
    // (-1 when it cannot be matched exactly); pos[m] = n.
    pos := make([]int, m+1)
    for i := range pos {
        pos[i] = -1
    }
    pos[m] = n
    p := n - 1
    for i := m - 1; i >= 0; i-- {
        for p >= 0 && word1[p] != word2[i] {
            p--
        }
        if p < 0 {
            break
        }
        pos[i] = p
        p--
    }
    ans := []int{}
    i, j := 0, 0
    used := false
    for j < m && i < n {
        if word1[i] == word2[j] {
            // Always take an exact match: it is the smallest index
            // this position can take, and the rest stays matchable.
            ans = append(ans, i)
            j++
            i++
        } else if !used && pos[j+1] >= i+1 {
            // Spend the one change here; the rest must then match
            // exactly, which pos[j+1] >= i+1 guarantees.
            ans = append(ans, i)
            used = true
            j++
            i++
        } else {
            i++
        }
    }
    if j == m {
        return ans
    }
    return []int{}
}
