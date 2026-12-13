// LeetCode 2901. Longest Unequal Adjacent Groups Subsequence II — Medium
// https://leetcode.com/problems/longest-unequal-adjacent-groups-subsequence-ii/
// Submission 2205988404 — Accepted, C#
//
// My thinking: same idea as the Python version — dp[i] is the
// longest valid subsequence ending at words[i], extended from any
// earlier word with a different group, the same length, and
// Hamming distance exactly 1. I remember predecessors and trace
// back from the longest end; any longest answer is accepted.
public class Solution {
    public IList<string> GetWordsInLongestSubsequence(string[] words, int[] groups) {
        int n = words.Length;
        int[] dp = new int[n];
        int[] prev = new int[n];
        for (int i = 0; i < n; i++) {
            dp[i] = 1;
            prev[i] = -1;
        }
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < i; j++) {
                if (groups[i] == groups[j]) continue;
                if (words[i].Length != words[j].Length) continue;
                int d = 0;
                for (int k = 0; k < words[i].Length; k++) {
                    if (words[i][k] != words[j][k]) {
                        d++;
                        if (d > 1) break;
                    }
                }
                if (d == 1 && dp[j] + 1 > dp[i]) {
                    dp[i] = dp[j] + 1;
                    prev[i] = j;
                }
            }
        }
        int end = 0;
        for (int i = 1; i < n; i++) {
            if (dp[i] > dp[end]) end = i;
        }
        List<string> res = new List<string>();
        while (end != -1) {
            res.Add(words[end]);
            end = prev[end];
        }
        res.Reverse();
        return res;
    }
}
