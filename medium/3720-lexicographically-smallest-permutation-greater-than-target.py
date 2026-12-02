# LeetCode 3720. Lexicographically Smallest Permutation Greater Than Target — Medium
# https://leetcode.com/problems/lexicographically-smallest-permutation-greater-than-target/
# Submission 2208196676 — Accepted, Python3 (761/761)
#
# My thinking: I need the smallest permutation of s that is
# strictly greater than target, so I look for the rightmost
# position where I can make the answer larger than target
# while keeping everything before it equal. I count the
# letters of s, then try each bump position from right to
# left: I first check that the prefix target[0..pos-1] can
# be built from the available letters, then I place the
# smallest available letter larger than target[pos] at that
# position, and finally I fill the rest with the remaining
# letters in ascending order — the smallest possible tail.
# A later bump position keeps a longer prefix equal to
# target, so the first position that works (scanning from
# the right) gives the smallest answer. If no position
# works, no permutation of s beats target and I return "".
# O(n^2) time, O(n) extra space.
class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        from collections import Counter
        counts = Counter(s)
        n = len(s)
        for pos in range(n - 1, -1, -1):
            remaining = dict(counts)
            ok = True
            for i in range(pos):
                ch = target[i]
                if remaining.get(ch, 0) == 0:
                    ok = False
                    break
                remaining[ch] -= 1
            if not ok:
                continue
            for code in range(ord(target[pos]) + 1, 123):
                ch = chr(code)
                if remaining.get(ch, 0) > 0:
                    remaining[ch] -= 1
                    tail = "".join(
                        letter * remaining[letter]
                        for letter in sorted(remaining)
                        if remaining[letter] > 0
                    )
                    return target[:pos] + ch + tail
        return ""
