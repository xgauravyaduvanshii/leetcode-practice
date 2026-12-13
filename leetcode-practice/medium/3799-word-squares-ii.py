# LeetCode 3799. Word Squares II — Medium
# https://leetcode.com/problems/word-squares-ii/
# Submission 2208555169 — Accepted, Python3 (1012/1012)
#
# My thinking: only the four corners of the square are constrained,
# so any 4 distinct words can be arranged as top, left, right, bottom
# and checked directly: top[0] must equal left[0], top[3] must equal
# right[0], bottom[0] must equal left[3], and bottom[3] must equal
# right[3]. With at most 15 words there are only 15*14*13*12 ordered
# 4-tuples, so I try them all, collect the ones that fit, and sort
# the result lexicographically.
from typing import List


class Solution:
    def wordSquares(self, words: List[str]) -> List[List[str]]:
        import itertools
        ans = []
        for top, left, right, bottom in itertools.permutations(words, 4):
            if top[0] == left[0] and top[3] == right[0] and bottom[0] == left[3] and bottom[3] == right[3]:
                ans.append([top, left, right, bottom])
        ans.sort()
        return ans
