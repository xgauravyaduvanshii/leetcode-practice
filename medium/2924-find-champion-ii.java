// LeetCode 2924. Find Champion II — Medium
// https://leetcode.com/problems/find-champion-ii/
// Submission 2206023079 — Accepted, Java
//
// My thinking: same idea as the Python version — count how many
// matches each team lost (in-degree). The champion is the one team
// with zero losses; if there is no such team, or more than one,
// there is no unique champion.
class Solution {
    public int findChampion(int n, int[][] edges) {
        int[] indegree = new int[n];
        for (int[] e : edges) {
            indegree[e[1]]++;
        }
        int champion = -1;
        for (int i = 0; i < n; i++) {
            if (indegree[i] == 0) {
                if (champion != -1) return -1;
                champion = i;
            }
        }
        return champion;
    }
}
