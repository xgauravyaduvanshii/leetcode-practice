# LeetCode 4062. Transform Array Using Pair Operations — Medium
# https://leetcode.com/problems/transform-array-using-pair-operations/
# Submission 2209425496 — Accepted, Python3
#
# My thinking: one operation replaces source[i], source[j] with
# source[i] + source[j] - delta, delta, so the pair's sum — and
# therefore the whole array's sum — never changes. Conversely, a
# pair's sum can be split between its two positions in any way, so
# with these operations any distribution of the same total can be
# reached. Source can become target exactly when the two sums are
# equal.
class Solution:
    def canTransform(self, source: list[int], target: list[int]) -> bool:
        return sum(source) == sum(target)
