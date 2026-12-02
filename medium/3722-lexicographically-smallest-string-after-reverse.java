// LeetCode 3722. Lexicographically Smallest String After Reverse — Medium
// https://leetcode.com/problems/lexicographically-smallest-string-after-reverse/
// Submission 2208198995 — Accepted, Java (999/999)
//
// My thinking: same idea as the Python version — the
// operation must reverse either the first k characters or
// the last k characters for some k from 1 to n, and
// exactly one operation is performed. There are only 2n
// candidates, so I simply try them all: for every k I
// build the string with the first k characters reversed
// and the string with the last k characters reversed, and
// I keep the lexicographically smallest result, starting
// from the original string (k = n on either side can leave
// it unchanged, and k = 1 never changes anything).
// O(n^2) time for the n string builds, O(n) extra space.
class Solution {
    public String lexSmallest(String s) {
        String best = s;
        int n = s.length();
        for (int k = 1; k <= n; k++) {
            String cand = new StringBuilder(s.substring(0, k)).reverse().toString()
                + s.substring(k);
            if (cand.compareTo(best) < 0) {
                best = cand;
            }
            cand = s.substring(0, n - k)
                + new StringBuilder(s.substring(n - k)).reverse().toString();
            if (cand.compareTo(best) < 0) {
                best = cand;
            }
        }
        return best;
    }
}
