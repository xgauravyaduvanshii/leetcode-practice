# LeetCode 3412. Find Mirror Score of a String — Medium
# https://leetcode.com/problems/find-mirror-score-of-a-string/
# Submission 2207318386 — Accepted, Python3

# My thinking:
# The mirror of a letter is the letter the same distance from the
# other end of the alphabet, so the mirror of s[i] is the letter at
# index 25 - (s[i] - 'a'). At each position I need the closest still
# unmarked index holding that mirror letter, and a stack per letter
# gives exactly that: the top of the mirror letter's stack is the
# nearest unmarked match, because nearer matches are pushed later and
# matched ones are popped. If the stack is non-empty I pop it, mark
# both positions by not pushing the current one, and add i - j to the
# score; otherwise I push i onto its own letter's stack for later.

class Solution:
    def calculateScore(self, s: str) -> int:
        stacks = [[] for _ in range(26)]
        score = 0
        for i, ch in enumerate(s):
            m = 25 - (ord(ch) - 97)
            if stacks[m]:
                j = stacks[m].pop()
                score += i - j
            else:
                stacks[ord(ch) - 97].append(i)
        return score
