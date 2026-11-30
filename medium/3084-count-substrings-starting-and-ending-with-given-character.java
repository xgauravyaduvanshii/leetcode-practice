// LeetCode 3084. Count Substrings Starting and Ending with Given Character — Medium
// https://leetcode.com/problems/count-substrings-starting-and-ending-with-given-character/
// Submission 2206537215 — Accepted, Java
//
// My thinking: same idea as the Python version — count how many
// times c occurs, then any substring starting and ending with c is
// a pair of occurrences (first at or before last), which is
// m * (m + 1) / 2 pairs.

class Solution {
    public long countSubstrings(String s, char c) {
        long m = 0;
        for (int i = 0; i < s.length(); i++) if (s.charAt(i) == c) m++;
        return m * (m + 1) / 2;
    }
}
