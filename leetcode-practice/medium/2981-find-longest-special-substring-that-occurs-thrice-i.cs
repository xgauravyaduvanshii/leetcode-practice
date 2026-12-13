// LeetCode 2981. Find Longest Special Substring That Occurs Thrice I — Medium
// https://leetcode.com/problems/find-longest-special-substring-that-occurs-thrice-i/
// Submission 2206264777 — Accepted, C#
//
// My thinking: same idea as the Python version — a special
// substring is one repeated letter, so any candidate of length k
// can only come from a run of that letter at least k long, and a
// run of length L holds L - k + 1 copies of it. I try lengths from
// longest to shortest, count how many copies of each letter's
// length-k substring the runs give, and the first length where some
// letter reaches 3 copies is the answer; if no length works, I
// return -1.
public class Solution {
    public int MaximumLength(string s) {
        int n = s.Length;
        for (int k = n; k >= 1; k--) {
            var cnt = new Dictionary<char, int>();
            int i = 0;
            while (i < n) {
                int j = i;
                while (j < n && s[j] == s[i]) j++;
                int len = j - i;
                if (len >= k) {
                    if (cnt.ContainsKey(s[i])) cnt[s[i]] += len - k + 1;
                    else cnt[s[i]] = len - k + 1;
                }
                i = j;
            }
            foreach (var v in cnt.Values) if (v >= 3) return k;
        }
        return -1;
    }
}
