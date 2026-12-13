# LeetCode 3305. Count of Substrings Containing Every Vowel and K Consonants I — Medium
# https://leetcode.com/problems/count-of-substrings-containing-every-vowel-and-k-consonants-i/
# Submission 2207091788 — Accepted, Python3

# My thinking:
# The limits are small (n <= 250), so I try every start index and grow
# the end, tracking which vowels have appeared and how many consonants
# are in the window. Consonants only grow as the end moves right, so I
# stop a start early once they pass k; a window counts exactly when all
# five vowels are present and the consonant count equals k.

class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        vowels = set("aeiou")
        n = len(word)
        total = 0
        for start in range(n):
            seen = set()
            cons = 0
            for end in range(start, n):
                ch = word[end]
                if ch in vowels:
                    seen.add(ch)
                else:
                    cons += 1
                    if cons > k:
                        break
                if len(seen) == 5 and cons == k:
                    total += 1
        return total
