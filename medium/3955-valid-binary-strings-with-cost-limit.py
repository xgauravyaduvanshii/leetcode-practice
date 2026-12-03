# LeetCode 3955. Valid Binary Strings With Cost Limit — Medium
# https://leetcode.com/problems/valid-binary-strings-with-cost-limit/
# Submission 2208922922 — Accepted, Python3 (850/850 testcases)
#
# My thinking: I build the strings left to right, one character at
# a time. At every position I can always put a '0', and I can put a
# '1' only when the previous character was not a '1' (no two
# consecutive ones) and the running cost — the sum of the indices
# where I placed '1's — stays within k. Every valid string is built
# exactly once this way, and nothing invalid is ever built, so the
# strings I collect when I reach the end are exactly the answer.
from typing import List


class Solution:
    def generateValidStrings(self, n: int, k: int) -> List[str]:
        answer: List[str] = []
        current: List[str] = []

        def build(pos: int, prev_one: bool, cost: int) -> None:
            if pos == n:
                answer.append("".join(current))
                return
            # Always allowed: put a '0'.
            current.append("0")
            build(pos + 1, False, cost)
            current.pop()
            # Put a '1' only if it stays valid and within budget.
            if not prev_one and cost + pos <= k:
                current.append("1")
                build(pos + 1, True, cost + pos)
                current.pop()

        build(0, False, 0)
        return answer
