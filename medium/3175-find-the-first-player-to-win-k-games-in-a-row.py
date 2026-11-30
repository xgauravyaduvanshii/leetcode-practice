# LeetCode 3175. Find the First Player to Win K Games in a Row — Medium
# https://leetcode.com/problems/find-the-first-player-to-win-k-games-in-a-row/
# Submission 2206750614 — Accepted, Python3
#
# My thinking: simulate the queue in place — the current
# champion holds a win streak, each challenger either takes
# the crown (resetting the streak to 1) or loses to it
# (streak + 1). The first champion to reach k wins in a row
# is the answer; if nobody reaches k, the strongest player
# ends up champion, so the loop's final champion is returned.

from typing import List


class Solution:
    def findWinningPlayer(self, skills: List[int], k: int) -> int:
        cur_idx = 0
        cur_skill = skills[0]
        wins = 0
        for i in range(1, len(skills)):
            if skills[i] > cur_skill:
                cur_skill = skills[i]
                cur_idx = i
                wins = 1
            else:
                wins += 1
            if wins == k:
                return cur_idx
        return cur_idx
