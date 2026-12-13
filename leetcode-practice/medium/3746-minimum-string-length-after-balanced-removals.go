// LeetCode 3746. Minimum String Length After Balanced Removals — Medium
// https://leetcode.com/problems/minimum-string-length-after-balanced-removals/
// Submission 2208289163 — Accepted, Go (680/680)
//
// My thinking: removing a balanced substring never
// changes the difference between the counts of 'a'
// and 'b', so at least |count('a') - count('b')|
// characters must survive. And that bound is reachable:
// keep deleting an adjacent "ab" or "ba" pair until
// only one letter is left, which leaves exactly that
// many characters. Here I count the 'a's, and the
// answer is the absolute difference between that count
// and the count of 'b's, which is len(s) minus the
// count of 'a's.
func minLengthAfterRemovals(s string) int {
    a := 0
    for _, c := range s {
        if c == 'a' {
            a++
        }
    }
    diff := a - (len(s) - a)
    if diff < 0 {
        return -diff
    }
    return diff
}
