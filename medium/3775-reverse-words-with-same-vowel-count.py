# LeetCode 3775. Reverse Words With Same Vowel Count — Medium
# https://leetcode.com/problems/reverse-words-with-same-vowel-count/
# Submission 2208435992 — Accepted, Python3 (1032/1032)
#
# My thinking: only the first word sets the target, so I count its
# vowels once and then walk the remaining words one by one. A word
# whose vowel count matches the target gets reversed in place and
# every other word stays exactly as it is; joining with single
# spaces rebuilds the sentence.
class Solution:
    def reverseWords(self, s: str) -> str:
        vowels = set('aeiou')
        words = s.split(' ')
        target = sum(1 for ch in words[0] if ch in vowels)
        result = [words[0]]
        for w in words[1:]:
            if sum(1 for ch in w if ch in vowels) == target:
                result.append(w[::-1])
            else:
                result.append(w)
        return ' '.join(result)
