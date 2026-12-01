# LeetCode 3306. Count of Substrings Containing Every Vowel and K Consonants II — Medium
# https://leetcode.com/problems/count-of-substrings-containing-every-vowel-and-k-consonants-ii/
# Submission 2207094758 — Accepted, Python3

# My thinking:
# Counting exactly k consonants is the difference of two "at least"
# counts: substrings with all five vowels and at least k consonants,
# minus the same with at least k + 1. For one threshold I slide a window
# over the word, shrinking the left edge while the window stays valid;
# once the left edge cannot shrink further, every start from 0 up to it
# gives a valid substring ending here, so I add left + 1.

class Solution:
    def countOfSubstrings(self, word: str, k: int) -> int:
        vowels = set("aeiou")

        def at_least(need: int) -> int:
            counts = {}
            cons = 0
            left = 0
            total = 0
            for right, ch in enumerate(word):
                if ch in vowels:
                    counts[ch] = counts.get(ch, 0) + 1
                else:
                    cons += 1
                # Shrink the left edge while the window stays valid.
                while left <= right and len(counts) == 5 and cons >= need:
                    first = word[left]
                    if first in vowels:
                        if counts[first] > 1:
                            counts[first] -= 1
                            left += 1
                        else:
                            break
                    elif cons > need:
                        cons -= 1
                        left += 1
                    else:
                        break
                if len(counts) == 5 and cons >= need:
                    total += left + 1
            return total

        return at_least(k) - at_least(k + 1)
