# LeetCode 3926. Count Valid Word Occurrences — Medium
# https://leetcode.com/problems/count-valid-word-occurrences/
# Submission 2208905109 — Accepted, Python3 (679/679 testcases)
#
# My thinking: I join the chunks into one string and scan it once,
# cutting it into words. A word is a maximal run of lowercase
# letters where a hyphen only joins when the characters on both
# sides of it are lowercase letters — any other hyphen, and any
# space, ends the word. I tally each word in a hash map as I find
# it, then answer every query by looking its word up in the map,
# which is O(total length) time.
class Solution:
    def countWordOccurrences(self, chunks: list[str], queries: list[str]) -> list[int]:
        s = "".join(chunks)
        freq = {}
        n = len(s)
        i = 0
        while i < n:
            if s[i].islower():
                j = i
                while j < n and (s[j].islower() or (
                    s[j] == "-"
                    and j > 0
                    and j + 1 < n
                    and s[j - 1].islower()
                    and s[j + 1].islower()
                )):
                    j += 1
                word = s[i:j]
                freq[word] = freq.get(word, 0) + 1
                i = j
            else:
                i += 1
        return [freq.get(q, 0) for q in queries]
