// LeetCode 3015. Count the Number of Houses at a Certain Distance I — Medium
// https://leetcode.com/problems/count-the-number-of-houses-at-a-certain-distance-i/
// Submission 2206361497 — Accepted, Java
//
// My thinking: same idea as the Python version — for every ordered
// pair of distinct houses take the smallest of the direct street
// distance and the two ways of using the extra x-y street, then
// tally the pairs by that distance.
class Solution {
    public int[] countOfPairs(int n, int x, int y) {
        int[] res = new int[n];
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= n; j++) {
                if (i == j) continue;
                int d = Math.min(Math.abs(i - j),
                        Math.min(Math.abs(i - x) + 1 + Math.abs(y - j),
                                 Math.abs(i - y) + 1 + Math.abs(x - j)));
                res[d - 1]++;
            }
        }
        return res;
    }
}
