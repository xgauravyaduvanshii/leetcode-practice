// LeetCode 3955. Valid Binary Strings With Cost Limit — Medium
// https://leetcode.com/problems/valid-binary-strings-with-cost-limit/
// Submission 2208923353 — Accepted, C# (850/850 testcases)
//
// My thinking: same idea as the Python version — I build the
// strings left to right, one character at a time. At every position
// I can always put a '0', and I can put a '1' only when the previous
// character was not a '1' (no two consecutive ones) and the running
// cost — the sum of the indices where I placed '1's — stays within
// k. Every valid string is built exactly once this way, and nothing
// invalid is ever built, so the strings I collect when I reach the
// end are exactly the answer.

using System.Collections.Generic;
using System.Text;

public class Solution {
    public IList<string> GenerateValidStrings(int n, int k) {
        var answer = new List<string>();
        var current = new StringBuilder();
        Build(0, false, 0);
        return answer;

        void Build(int pos, bool prevOne, int cost) {
            if (pos == n) {
                answer.Add(current.ToString());
                return;
            }
            // Always allowed: put a '0'.
            current.Append('0');
            Build(pos + 1, false, cost);
            current.Length--;
            // Put a '1' only if it stays valid and within budget.
            if (!prevOne && cost + pos <= k) {
                current.Append('1');
                Build(pos + 1, true, cost + pos);
                current.Length--;
            }
        }
    }
}
