# LeetCode 3727. Maximum Alternating Sum of Squares — Medium
# https://leetcode.com/problems/maximum-alternating-sum-of-squares/
# Submission 2208203239 — Accepted, Python3 (691/691)
#
# My thinking: only the squares of the numbers matter, since
# each element enters the score squared and the sign of the
# original number is irrelevant. After sorting the squares
# in descending order, the even positions (0, 2, 4, ...) get
# a plus sign and the odd positions a minus sign, and there
# are ceil(n / 2) even positions. So I add the largest
# ceil(n / 2) squares and subtract the remaining floor(n / 2)
# squares — putting the biggest squares on the plus side is
# optimal because every square's sign is fixed by its rank.
# O(n log n) time, O(n) extra space.
class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        squares = sorted((x * x for x in nums), reverse=True)
        plus = (len(squares) + 1) // 2
        return sum(squares[:plus]) - sum(squares[plus:])
