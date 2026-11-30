# LeetCode 3081. Replace Question Marks in String to Minimize Its Value — Medium
# https://leetcode.com/problems/replace-question-marks-in-string-to-minimize-its-value/
# Submission 2206419515 — Accepted, Python3
#
# My thinking: a letter that appears c times in the final string
# contributes c * (c - 1) / 2 to the value, so adding one more
# occurrence of it costs exactly its current count. Each '?' should
# therefore go to a letter with the smallest current count — a
# min-heap of (count, letter) hands those out, and breaking ties by
# the smallest letter makes the result lexicographically smallest
# among all minimum-value strings.

import heapq
from typing import List


class Solution:
    def minimizeStringValue(self, s: str) -> str:
        cnt = [0] * 26
        for ch in s:
            if ch != "?":
                cnt[ord(ch) - 97] += 1
        heap = [(cnt[i], i) for i in range(26)]
        heapq.heapify(heap)
        res = []
        for ch in s:
            if ch == "?":
                c, i = heapq.heappop(heap)
                res.append(chr(i + 97))
                heapq.heappush(heap, (c + 1, i))
            else:
                res.append(ch)
        return "".join(res)
