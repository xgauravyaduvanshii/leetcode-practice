// LeetCode 4133. Longest Mirror Subsequence — Hard
// https://leetcode.com/problems/longest-mirror-subsequence/
// Submission 2211121364 — Accepted, Go (794/794 testcases)
//
// My thinking: a mirror subsequence splits into a left half and a
// right half with equal sums, optionally with one middle element. For
// every split point I collect all (count, sum) pairs achievable from
// the prefix and from the suffix, then match pairs with the same count
// and sum: a match gives an even mirror of length 2*count, and
// allowing a middle element gives an odd mirror of length 2*count+1.
// The best over all split points is the answer.
func newTable(n int) [][][]bool {
    table := make([][][]bool, n+1)
    for i := range table {
        table[i] = make([][]bool, n+1)
        for c := range table[i] {
            table[i][c] = make([]bool, 2001)
        }
    }
    return table
}

func longestMirrorSubsequence(nums []int) int {
    n := len(nums)
    offset := 1000
    pref := newTable(n)
    pref[0][0][offset] = true
    for i := 0; i < n; i++ {
        for c := 0; c <= n; c++ {
            copy(pref[i+1][c], pref[i][c])
        }
        for c := n - 1; c >= 0; c-- {
            for s := 0; s < 2001; s++ {
                if pref[i][c][s] {
                    t := s + nums[i]
                    if t >= 0 && t < 2001 {
                        pref[i+1][c+1][t] = true
                    }
                }
            }
        }
    }
    suff := newTable(n)
    suff[n][0][offset] = true
    for i := n - 1; i >= 0; i-- {
        for c := 0; c <= n; c++ {
            copy(suff[i][c], suff[i+1][c])
        }
        for c := n - 1; c >= 0; c-- {
            for s := 0; s < 2001; s++ {
                if suff[i+1][c][s] {
                    t := s + nums[i]
                    if t >= 0 && t < 2001 {
                        suff[i][c+1][t] = true
                    }
                }
            }
        }
    }
    ans := 1
    for split := 0; split <= n; split++ {
        for c := 0; c <= n/2; c++ {
            for s := 0; s < 2001; s++ {
                if pref[split][c][s] && suff[split][c][s] && 2*c > ans {
                    ans = 2 * c
                }
            }
        }
    }
    for mid := 0; mid < n; mid++ {
        for c := 0; c <= n/2; c++ {
            for s := 0; s < 2001; s++ {
                if pref[mid][c][s] && suff[mid+1][c][s] && 2*c+1 > ans {
                    ans = 2*c + 1
                }
            }
        }
    }
    return ans
}
