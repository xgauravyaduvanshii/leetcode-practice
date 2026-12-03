// LeetCode 3839. Number of Prefix Connected Groups — Medium
// https://leetcode.com/problems/number-of-prefix-connected-groups/
// Submission 2208704600 — Accepted, C# (1029/1029)
//
// My thinking: two words are prefix-connected exactly when their first
// k letters are identical, and "connected group" just means a set of
// words that all share the same k-length prefix — so the groups are
// simply the buckets you get by grouping words on their first k
// letters. Words shorter than k have no k-length prefix at all, so
// they cannot join any group and I ignore them. Duplicates are
// separate words, so they still count towards their bucket's size.
// I count how many words land in each prefix bucket and add up how
// many buckets hold at least two words.
public class Solution {
    public int PrefixConnected(string[] words, int k) {
        var counts = new Dictionary<string, int>();
        foreach (var word in words) {
            if (word.Length < k) continue;
            var prefix = word.Substring(0, k);
            counts[prefix] = counts.GetValueOrDefault(prefix) + 1;
        }
        int ans = 0;
        foreach (var c in counts.Values) {
            if (c >= 2) ans++;
        }
        return ans;
    }
}
