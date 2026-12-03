// LeetCode 3784. Minimum Deletion Cost to Make All Characters Equal — Medium
// https://leetcode.com/problems/minimum-deletion-cost-to-make-all-characters-equal/
// Submission 2208536999 — Accepted, C# (675/675)
//
// My thinking: the final string must be non-empty and all one letter,
// so I pick a letter to keep and delete everything else. Keeping a
// letter c costs the total cost of all characters minus the cost of
// the c's I keep (deleting the rest is forced). To pay the least I
// keep the letter whose characters have the largest total cost, and
// the answer is the total cost minus that largest kept sum.
public class Solution {
    public long MinCost(string s, int[] cost) {
        long total = 0;
        var keep = new Dictionary<char, long>();
        for (int i = 0; i < s.Length; i++) {
            total += cost[i];
            if (keep.ContainsKey(s[i])) keep[s[i]] += cost[i];
            else keep[s[i]] = cost[i];
        }
        long best = 0;
        foreach (var v in keep.Values) best = Math.Max(best, v);
        return total - best;
    }
}
