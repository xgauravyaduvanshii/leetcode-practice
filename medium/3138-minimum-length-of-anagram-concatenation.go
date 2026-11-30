// LeetCode 3138. Minimum Length of Anagram Concatenation — Medium
// https://leetcode.com/problems/minimum-length-of-anagram-concatenation/
// Submission 2206726466 — Accepted, Go
//
// My thinking: same idea as the Python version — the answer must
// divide the length, so try every divisor d from smallest upward
// and take the first where every block of length d has the same
// 26 letter counts as the first block.

func minAnagramLength(s string) int {
    n := len(s)
    for d := 1; d <= n; d++ {
        if n%d != 0 {
            continue
        }
        base := [26]int{}
        for i := 0; i < d; i++ {
            base[s[i]-'a']++
        }
        ok := true
        for i := d; i < n; i += d {
            cnt := [26]int{}
            for j := i; j < i+d; j++ {
                cnt[s[j]-'a']++
            }
            if cnt != base {
                ok = false
                break
            }
        }
        if ok {
            return d
        }
    }
    return n
}
