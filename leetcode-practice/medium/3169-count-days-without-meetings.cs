// LeetCode 3169. Count Days Without Meetings — Medium
// https://leetcode.com/problems/count-days-without-meetings/
// Submission 2206748728 — Accepted, C#
//
// My thinking: same idea as the Python version — sort meetings
// by start, sweep once keeping the merged busy end, and count
// the gaps before each meeting plus the tail after the last one.

public class Solution {
    public int CountDays(int days, int[][] meetings) {
        Array.Sort(meetings, (a, b) => a[0].CompareTo(b[0]));
        long prevEnd = 0;
        long free = 0;
        foreach (var m in meetings) {
            if (m[0] > prevEnd + 1) free += m[0] - prevEnd - 1;
            prevEnd = Math.Max(prevEnd, m[1]);
        }
        free += days - prevEnd;
        return (int)free;
    }
}
