// LeetCode 3211. Generate Binary Strings Without Adjacent Zeros — Medium
// https://leetcode.com/problems/generate-binary-strings-without-adjacent-zeros/
// Submission 2206769587 — Accepted, C#
//
// My thinking: same idea as the Python version — DFS building
// left to right, "1" always allowed, "0" only after a non-"0".

public class Solution {
    public IList<string> ValidStrings(int n) {
        var res = new List<string>();
        void Dfs(string cur) {
            if (cur.Length == n) {
                res.Add(cur);
                return;
            }
            Dfs(cur + "1");
            if (cur.Length == 0 || cur[cur.Length - 1] != '0') {
                Dfs(cur + "0");
            }
        }
        Dfs("");
        return res;
    }
}
