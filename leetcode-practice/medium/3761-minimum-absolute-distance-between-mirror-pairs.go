// LeetCode 3761. Minimum Absolute Distance Between Mirror Pairs — Medium
// https://leetcode.com/problems/minimum-absolute-distance-between-mirror-pairs/
// Submission 2208421301 — Accepted, Go (742/742)
//
// My thinking: a pair (i, j) is a mirror pair exactly when the
// number at j equals the digit-reversal of the number at i. So I
// walk left to right remembering, for each value seen, the latest
// index where its reversal appeared; whenever the current value
// was seen as a reversal before, that gives a mirror pair, and
// keeping only the latest index is enough because the closest
// pair for this value uses the nearest earlier match. No match
// at all means -1.
func minMirrorPairDistance(nums []int) int {
    last := make(map[int]int)
    answer := 1 << 60
    for i, x := range nums {
        if j, ok := last[x]; ok {
            if i-j < answer {
                answer = i - j
            }
        }
        rev := 0
        v := x
        for v > 0 {
            rev = rev*10 + v%10
            v /= 10
        }
        last[rev] = i
    }
    if answer == 1<<60 {
        return -1
    }
    return answer
}
