// LeetCode 3106. Lexicographically Smallest String After Operations With Constraint — Medium
// https://leetcode.com/problems/lexicographically-smallest-string-after-operations-with-constraint/
// Submission 2206685056 — Accepted, Java
//
// My thinking: same idea as the Python version — walk left to
// right, turning each letter into 'a' while the budget covers its
// cyclic distance; at the first letter we cannot afford, move it
// down by the whole remaining budget and stop.

class Solution {
    public String getSmallestString(String s, int k) {
        char[] a = s.toCharArray();
        int rem = k;
        for (int i = 0; i < a.length; i++) {
            int d = a[i] - 'a';
            int dist = Math.min(d, 26 - d);
            if (dist <= rem) {
                a[i] = 'a';
                rem -= dist;
            } else {
                a[i] = (char) ('a' + d - rem);
                rem = 0;
                break;
            }
        }
        return new String(a);
    }
}
