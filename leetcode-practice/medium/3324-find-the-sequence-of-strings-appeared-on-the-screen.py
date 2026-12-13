# LeetCode 3324. Find the Sequence of Strings Appeared on the Screen — Medium
# https://leetcode.com/problems/find-the-sequence-of-strings-appeared-on-the-screen/
# Submission 2207109488 — Accepted, Python3

# My thinking:
# Key 1 only ever appends an "a", and key 2 only advances the last
# character, so each character of the target is built from scratch:
# append "a", then press key 2 until that last character walks up to
# the target character ("z" wraps to "a", but the walk never needs to
# wrap because it starts at "a" and only moves forward). Every string
# the screen shows along the way goes into the answer, in order, and
# this is the minimum because each key press changes exactly one thing.

from typing import List


class Solution:
    def stringSequence(self, target: str) -> List[str]:
        ans = []
        cur = []
        for ch in target:
            cur.append("a")
            ans.append("".join(cur))
            while cur[-1] != ch:
                cur[-1] = chr(ord(cur[-1]) + 1)
                ans.append("".join(cur))
        return ans
