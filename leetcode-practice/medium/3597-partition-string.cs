// LeetCode 3597. Partition String — Medium
// https://leetcode.com/problems/partition-string/
// Submission 2207857867 — Accepted, C# (733/733)
//
// My thinking: same idea as the Python version — scan s left to
// right, growing the current segment one character at a time.
// The moment the segment has never been seen before, record it,
// mark it seen, and start a fresh segment at the next character.
// A trailing segment that never turns new is simply never
// recorded, so it is dropped for free. A HashSet gives O(1)
// lookups and a StringBuilder keeps the growing segment cheap.
public class Solution {
    public IList<string> PartitionString(string s) {
        var seen = new HashSet<string>();
        var segments = new List<string>();
        var current = new System.Text.StringBuilder();
        foreach (char ch in s) {
            current.Append(ch);
            string segment = current.ToString();
            if (!seen.Contains(segment)) {
                seen.Add(segment);
                segments.Add(segment);
                current.Clear();
            }
        }
        return segments;
    }
}
