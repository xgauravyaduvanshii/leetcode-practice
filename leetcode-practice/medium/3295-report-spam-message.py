# LeetCode 3295. Report Spam Message — Medium
# https://leetcode.com/problems/report-spam-message/
# Submission 2207073532 — Accepted, Python3

# My thinking:
# A message is spam when at least two of its words appear in the banned
# list, so I put the banned words in a set and count how many message
# words are in it, stopping early as soon as the count reaches two.

from typing import List


class Solution:
    def reportSpam(self, message: List[str], bannedWords: List[str]) -> bool:
        banned = set(bannedWords)
        count = 0
        for word in message:
            if word in banned:
                count += 1
                if count >= 2:
                    return True
        return False
