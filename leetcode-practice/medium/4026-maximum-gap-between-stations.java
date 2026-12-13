// LeetCode 4026. Maximum Gap Between Stations — Medium
// https://leetcode.com/problems/maximum-gap-between-stations/
// Submission 2209299834 — Accepted, Java
//
// My thinking: same idea as the Python version — the biggest gap
// sits between some pair of consecutive workers, so seat the
// workers before the split at the leftmost matching stations and
// the workers from the split on at the rightmost matching stations.
// The earliest pass scans left to right, the latest pass right to
// left, and the answer is the largest latest[i] - earliest[i-1].
class Solution {
    public int maximumGap(String skill, String station) {
        int n = skill.length();
        if (n == 1) return 0;
        int[] earliest = new int[n];
        int j = 0;
        for (int i = 0; i < n; i++) {
            while (station.charAt(j) != skill.charAt(i)) j++;
            earliest[i] = j++;
        }
        int[] latest = new int[n];
        j = station.length() - 1;
        for (int i = n - 1; i >= 0; i--) {
            while (station.charAt(j) != skill.charAt(i)) j--;
            latest[i] = j--;
        }
        int ans = 0;
        for (int i = 1; i < n; i++) ans = Math.max(ans, latest[i] - earliest[i - 1]);
        return ans;
    }
}
