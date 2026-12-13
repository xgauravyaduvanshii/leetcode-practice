// LeetCode 3029. Minimum Time to Revert Word to Initial State I — Medium
// https://leetcode.com/problems/minimum-time-to-revert-word-to-initial-state-i/
// Submission 2206381299 — Accepted, C#
//
// My thinking: same idea as the Python version — after t seconds the
// surviving suffix word[t*k:] must equal the prefix it has to match,
// word[:n - t*k], and once t*k reaches the word length the whole
// word can be rebuilt, so I try t = 1, 2, ... and take the first
// one that fits.
public class Solution {
    public int MinimumTimeToInitialState(string word, int k) {
        int n = word.Length;
        for (int t = 1; ; t++) {
            int removed = t * k;
            if (removed >= n) return t;
            bool ok = true;
            for (int i = removed; i < n; i++) {
                if (word[i] != word[i - removed]) { ok = false; break; }
            }
            if (ok) return t;
        }
    }
}
