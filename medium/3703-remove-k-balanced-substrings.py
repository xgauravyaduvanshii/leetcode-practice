# LeetCode 3703. Remove K-Balanced Substrings — Medium
# https://leetcode.com/problems/remove-k-balanced-substrings/
# Submission 2208187963 — Accepted, Python3 (1014/1014)
#
# My thinking: I scan the string once, keeping a stack of
# character runs — each run is a character together with
# how many times it repeats consecutively. After adding
# each character, I check whether the top two runs are '('
# followed by ')' with both counts at least k: if so, those
# k '(' and k ')' form a k-balanced substring, so I subtract
# k from each run (in blocks of k, not the whole run) and
# drop any run that reaches zero. I repeat the check because
# removing a pair can expose a new '(' run directly under a
# ')' run, which may itself be removable. At the end the
# stack holds exactly the characters that survive, so I
# rebuild the string from the remaining runs. O(n) time,
# O(n) extra space.
class Solution:
    def removeSubstring(self, s: str, k: int) -> str:
        stack = []  # each entry: [character, count]
        for ch in s:
            if stack and stack[-1][0] == ch:
                stack[-1][1] += 1
            else:
                stack.append([ch, 1])
            while (
                len(stack) >= 2
                and stack[-2][0] == "("
                and stack[-1][0] == ")"
                and stack[-2][1] >= k
                and stack[-1][1] >= k
            ):
                stack[-2][1] -= k
                stack[-1][1] -= k
                if stack[-1][1] == 0 and stack[-2][1] == 0:
                    stack.pop()
                    stack.pop()
                elif stack[-1][1] == 0:
                    stack.pop()
                elif stack[-2][1] == 0:
                    stack.pop(-2)
        return "".join(ch * count for ch, count in stack)
