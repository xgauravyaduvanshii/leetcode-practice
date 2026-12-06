# LeetCode 4130. Time Needed to Receive Candy — Medium
# https://leetcode.com/problems/time-needed-to-receive-candy/
# Submission 2210402584 — Accepted, Python3 (985/985 testcases)
#
# My thinking: candy is handed out in 5-minute rounds. In each round
# the children take up to 8 candies and the adults up to 4, and any
# capacity one side leaves unused can be filled by the other side. I
# simulate round by round, subtracting what each side took, until every
# child has received candy; each round adds 5 minutes to the answer.
class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        adults = numAdults
        children = numChildren + 1
        time = 0
        while True:
            child_take = min(8, children)
            adult_take = min(4, adults)
            child_unused = 8 - child_take
            adult_unused = 4 - adult_take
            child_take += min(adult_unused, children - child_take)
            adult_take += min(child_unused, adults - adult_take)
            children -= child_take
            adults -= adult_take
            if children == 0:
                return time
            time += 5
