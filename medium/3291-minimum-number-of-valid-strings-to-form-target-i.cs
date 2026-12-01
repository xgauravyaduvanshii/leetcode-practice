// LeetCode 3291. Minimum Number of Valid Strings to Form Target I — Medium
// https://leetcode.com/problems/minimum-number-of-valid-strings-to-form-target-i/
// Submission 2207070581 — Accepted, C#
//
// My thinking: same idea as the Python version — a trie of all the words
// gives every valid prefix, and dp[i] is the fewest valid strings needed
// to form target[i:]; from each position I walk the trie along the target
// and take 1 + dp[j+1] for every prefix ending at j, scanning from the
// end so dp[0] is the answer (-1 when it cannot be covered).

public class Solution {
    public int MinValidStrings(string[] words, string target) {
        var trie = new List<Dictionary<char, int>> { new Dictionary<char, int>() };
        foreach (var w in words) {
            int node = 0;
            foreach (char ch in w) {
                if (!trie[node].TryGetValue(ch, out int nxt)) {
                    nxt = trie.Count;
                    trie[node][ch] = nxt;
                    trie.Add(new Dictionary<char, int>());
                }
                node = nxt;
            }
        }
        int n = target.Length;
        const int INF = int.MaxValue / 2;
        var dp = new int[n + 1];
        for (int i = 0; i <= n; i++) dp[i] = INF;
        dp[n] = 0;
        for (int i = n - 1; i >= 0; i--) {
            int node = 0;
            for (int j = i; j < n; j++) {
                if (!trie[node].TryGetValue(target[j], out node)) break;
                if (dp[j + 1] != INF) dp[i] = Math.Min(dp[i], dp[j + 1] + 1);
            }
        }
        return dp[0] == INF ? -1 : dp[0];
    }
}
