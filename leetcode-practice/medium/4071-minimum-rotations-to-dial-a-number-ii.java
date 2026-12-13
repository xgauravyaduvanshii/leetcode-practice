// LeetCode 4071. Minimum Rotations to Dial a Number II — Medium
// https://leetcode.com/problems/minimum-rotations-to-dial-a-number-ii/
// Submission 2209441098 — Accepted, Java
//
// My thinking: same idea as the Python version — dialing costs the
// circular distance min(d, 10-d) between consecutive digits, starting
// from 0. Reversing the suffix s[k..] keeps the suffix's internal
// transitions (the distance is symmetric, so reversing their order
// changes nothing) and only changes the step into the suffix: from
// prev -> digits[k] it becomes prev -> digits[n-1]. So for each k
// the cost is base - dist(prev, digits[k]) + dist(prev, last), and
// I take the minimum over k (and the no-reversal base cost).
class Solution {
    public int minRotations(int n, String s) {
        int[] d = new int[n];
        for (int i = 0; i < n; i++) d[i] = s.charAt(i) - '0';
        int base = dist(0, d[0]);
        for (int i = 1; i < n; i++) base += dist(d[i - 1], d[i]);
        int ans = base;
        int last = d[n - 1];
        for (int k = 0; k < n; k++) {
            int prev = k > 0 ? d[k - 1] : 0;
            ans = Math.min(ans, base - dist(prev, d[k]) + dist(prev, last));
        }
        return ans;
    }

    private int dist(int a, int b) {
        int diff = Math.abs(a - b);
        return diff <= 5 ? diff : 10 - diff;
    }
}
