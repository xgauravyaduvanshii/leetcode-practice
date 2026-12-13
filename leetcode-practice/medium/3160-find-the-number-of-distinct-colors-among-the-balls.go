// LeetCode 3160. Find the Number of Distinct Colors Among the Balls — Medium
// https://leetcode.com/problems/find-the-number-of-distinct-colors-among-the-balls/
// Submission 2206743782 — Accepted, Go
//
// My thinking: same idea as the Python version — a map from ball
// to its current colour and a count per colour; recolouring a
// ball decrements its old colour (deleting it at zero) and the
// answer after each query is the number of colours with a
// non-zero count.

func queryResults(limit int, queries [][]int) []int {
    ball := make(map[int]int)
    cnt := make(map[int]int)
    ans := make([]int, 0, len(queries))
    for _, q := range queries {
        b, c := q[0], q[1]
        if old, ok := ball[b]; ok {
            cnt[old]--
            if cnt[old] == 0 {
                delete(cnt, old)
            }
        }
        ball[b] = c
        cnt[c]++
        ans = append(ans, len(cnt))
    }
    return ans
}
