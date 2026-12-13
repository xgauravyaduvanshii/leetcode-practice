// LeetCode 3324. Find the Sequence of Strings Appeared on the Screen — Medium
// https://leetcode.com/problems/find-the-sequence-of-strings-appeared-on-the-screen/
// Submission 2207110374 — Accepted, Go
//
// My thinking: key 1 only ever appends an "a", and key 2 only advances
// the last character, so each character of the target is built from
// scratch: append "a", then press key 2 until that last character walks
// up to the target character ("z" wraps to "a", but the walk never needs
// to wrap because it starts at "a" and only moves forward). Every string
// the screen shows along the way goes into the answer, in order, and this
// is the minimum because each key press changes exactly one thing.

func stringSequence(target string) []string {
    ans := []string{}
    cur := []byte{}
    for i := 0; i < len(target); i++ {
        cur = append(cur, 'a')
        ans = append(ans, string(cur))
        for cur[len(cur)-1] != target[i] {
            cur[len(cur)-1]++
            ans = append(ans, string(cur))
        }
    }
    return ans
}
