# LeetCode 3160. Find the Number of Distinct Colors Among the Balls — Medium
# https://leetcode.com/problems/find-the-number-of-distinct-colors-among-the-balls/
# Submission 2206743430 — Accepted, Python3
#
# My thinking: track each ball's current colour and a count of
# balls per colour. A query recolours one ball: decrement its old
# colour (dropping the colour when its count hits zero), set the
# new colour, and the number of distinct colours is just the
# number of keys left in the count map.

from typing import List


class Solution:
    def queryResults(
        self, limit: int, queries: List[List[int]]
    ) -> List[int]:
        ball = {}
        cnt = {}
        ans = []
        for b, c in queries:
            if b in ball:
                old = ball[b]
                cnt[old] -= 1
                if cnt[old] == 0:
                    del cnt[old]
            ball[b] = c
            cnt[c] = cnt.get(c, 0) + 1
            ans.append(len(cnt))
        return ans
