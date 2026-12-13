// LeetCode 3175. Find the First Player to Win K Games in a Row — Medium
// https://leetcode.com/problems/find-the-first-player-to-win-k-games-in-a-row/
// Submission 2206750968 — Accepted, Java
//
// My thinking: same idea as the Python version — track the
// current champion and its win streak; a stronger challenger
// takes the crown with a fresh streak of 1, otherwise the
// streak grows, and the first champion to reach k is returned
// (or the final champion if nobody reaches k).

class Solution {
    public int findWinningPlayer(int[] skills, int k) {
        int curIdx = 0;
        int curSkill = skills[0];
        int wins = 0;
        for (int i = 1; i < skills.length; i++) {
            if (skills[i] > curSkill) {
                curSkill = skills[i];
                curIdx = i;
                wins = 1;
            } else {
                wins++;
            }
            if (wins == k) return curIdx;
        }
        return curIdx;
    }
}
