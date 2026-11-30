# LeetCode 3039. Apply Operations to Make String Empty — Medium
# https://leetcode.com/problems/apply-operations-to-make-string-empty/
# Submission 2206390123 — Accepted, Python3
#
# My thinking: each operation removes the first surviving occurrence
# of every letter, so round r removes exactly the r-th occurrence of
# each letter. The last round is round max-frequency, and the string
# right before it is just the characters removed in that round — the
# max-frequency-th occurrence of each letter that appears that often
# — kept in their original order.

class Solution:
    def lastNonEmptyString(self, s: str) -> str:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1
        mx = max(freq.values())
        seen = {}
        out = []
        for ch in s:
            seen[ch] = seen.get(ch, 0) + 1
            if seen[ch] == mx:
                out.append(ch)
        return "".join(out)
