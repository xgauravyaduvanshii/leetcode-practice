# LeetCode 3403. Find the Lexicographically Largest String From the Box I — Medium
# https://leetcode.com/problems/find-the-lexicographically-largest-string-from-the-box-i/
# Submission 2207300319 — Accepted, Python3

# My thinking:
# Any piece of a split has to leave at least one character for every
# other piece, so a piece can be at most n - numFriends + 1 characters
# long. For two or more friends, every substring of word that short can
# appear as a piece — a first piece, a last piece, or (with three or
# more friends) a middle piece — and the longest substring of length at
# most that bound is always attainable: if it started in the middle,
# the suffix starting there would be longer and larger still. So the
# answer is simply the lexicographically largest substring of word of
# length at most n - numFriends + 1, which is the largest of the
# length-bounded slices starting at each position. With one friend
# there is only one split, the whole word, so that case is special.

from typing import List


class Solution:
    def answerString(self, word: str, numFriends: int) -> str:
        if numFriends == 1:
            return word
        k = len(word) - numFriends + 1
        return max(word[i:i + k] for i in range(len(word)))
