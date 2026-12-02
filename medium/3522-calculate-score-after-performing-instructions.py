# LeetCode 3522. Calculate Score After Performing Instructions — Medium
# https://leetcode.com/problems/calculate-score-after-performing-instructions/
# Submission 2207562043 — Accepted, Python3 (646/646)
#
# My thinking: just simulate the process exactly as described. Keep
# a visited flag per index and a program counter starting at 0: an
# "add" adds values[i] to the score and moves to i + 1, a "jump"
# moves to i + values[i] without changing the score. Stop as soon as
# the counter leaves the array or lands on an index already visited
# (that instruction is not executed again). The score at that point
# is the answer.
class Solution:
    def calculateScore(self, instructions: List[str], values: List[int]) -> int:
        n = len(instructions)
        visited = [False] * n
        i = 0
        score = 0
        while 0 <= i < n and not visited[i]:
            visited[i] = True
            if instructions[i] == "add":
                score += values[i]
                i += 1
            else:
                i += values[i]
        return score
