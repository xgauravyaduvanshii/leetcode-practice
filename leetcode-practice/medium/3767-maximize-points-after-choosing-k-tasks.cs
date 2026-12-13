// LeetCode 3767. Maximize Points After Choosing K Tasks — Medium
// https://leetcode.com/problems/maximize-points-after-choosing-k-tasks/
// Submission 2208429166 — Accepted, C# (590/590)
//
// My thinking: start by doing every task with technique 1, then
// consider switching a task to technique 2 only when it gains
// points. At least k tasks must stay on technique 1, so at most
// n - k tasks may switch — and the best switches are the largest
// positive gains, so I sort the gains and take the top ones.
public class Solution {
    public long MaxPoints(int[] technique1, int[] technique2, int k) {
        long total = 0;
        foreach (int v in technique1) {
            total += v;
        }
        int n = technique1.Length;
        long[] deltas = new long[n];
        for (int i = 0; i < n; i++) {
            deltas[i] = (long)technique2[i] - technique1[i];
        }
        Array.Sort(deltas);
        Array.Reverse(deltas);
        for (int i = 0; i < n - k; i++) {
            if (deltas[i] > 0) {
                total += deltas[i];
            }
        }
        return total;
    }
}
