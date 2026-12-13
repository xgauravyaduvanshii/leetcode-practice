# LeetCode 3597. Partition String — Medium
# https://leetcode.com/problems/partition-string/
# Submission 2207856121 — Accepted, Python3 (733/733)
#
# My thinking: I scan s left to right, growing the current segment
# one character at a time. The moment the segment has never been
# seen before I record it, mark it seen, and start a fresh segment
# at the next character — that is exactly the procedure, since a
# segment is cut as soon as it becomes new. A trailing segment that
# never turns new is simply never recorded, so it is dropped for
# free. A set gives O(1) lookups, so the whole pass is O(n^2) in
# the worst case only through string building, O(n) space.
from typing import List


class Solution:
    def partitionString(self, s: str) -> List[str]:
        seen = set()
        segments = []
        current = []
        for ch in s:
            current.append(ch)
            segment = "".join(current)
            if segment not in seen:
                seen.add(segment)
                segments.append(segment)
                current = []
        return segments
