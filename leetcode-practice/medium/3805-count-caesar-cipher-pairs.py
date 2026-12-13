# LeetCode 3805. Count Caesar Cipher Pairs — Medium
# https://leetcode.com/problems/count-caesar-cipher-pairs/
# Submission 2208562870 — Accepted, Python3 (1004/1004)
#
# My thinking: shifting every letter of a word by the same amount does
# not change the gaps between neighbouring letters, so two words are
# similar exactly when their gap patterns match. I turn each word into
# the tuple of differences between consecutive letters (mod 26) and
# count how many words share each pattern. Words with the same pattern
# form pairs with each other, so each group of size c adds c choose 2
# pairs. Single-letter words all have the empty pattern, so they all
# pair with each other.
class Solution:
    def countPairs(self, words: List[str]) -> int:
        from collections import Counter
        cnt = Counter()
        for w in words:
            key = tuple((ord(w[i + 1]) - ord(w[i])) % 26 for i in range(len(w) - 1))
            cnt[key] += 1
        return sum(c * (c - 1) // 2 for c in cnt.values())
