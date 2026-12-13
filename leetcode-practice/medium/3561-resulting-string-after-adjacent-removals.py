# LeetCode 3561. Resulting String After Adjacent Removals — Medium
# https://leetcode.com/problems/resulting-string-after-adjacent-removals/
# Submission 2207809752 — Accepted, Python3 (919/919)
#
# My thinking: scan left to right keeping a stack of the
# surviving prefix. A new letter only ever meets the last
# survivor, so if the two are consecutive in the alphabet
# (circular — 'a' and 'z' count, a difference of 1 or 25
# mod 26) they cancel each other: pop the stack and drop the
# letter. Otherwise push the letter. Whatever is left in the
# stack is the final string, because every removal happens at
# the boundary between the new letter and the survivors.
class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and (ord(ch) - ord(stack[-1])) % 26 in (1, 25):
                stack.pop()
            else:
                stack.append(ch)
        return "".join(stack)
