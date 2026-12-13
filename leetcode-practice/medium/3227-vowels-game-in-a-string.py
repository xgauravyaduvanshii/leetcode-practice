# LeetCode 3227. Vowels Game in a String — Medium
# https://leetcode.com/problems/vowels-game-in-a-string/
# Submission 2206822686 — Accepted, Python3
#
# My thinking: this is a brain teaser, not a game tree. If the
# string has no vowels Alice cannot move and loses. If the vowel
# count is odd she deletes the whole string at once and wins; if
# it is even (and positive) she deletes a substring holding all
# but one vowel, leaving a single vowel Bob cannot remove (1 is
# odd, Bob needs an even count). So Alice wins exactly when the
# string contains any vowel.

class Solution:
    def doesAliceWin(self, s: str) -> bool:
        return any(c in "aeiou" for c in s)
