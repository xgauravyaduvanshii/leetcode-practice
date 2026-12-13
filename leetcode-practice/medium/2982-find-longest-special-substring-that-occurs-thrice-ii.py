# LeetCode 2982. Find Longest Special Substring That Occurs Thrice II — Medium
# https://leetcode.com/problems/find-longest-special-substring-that-occurs-thrice-ii/
# Submission 2206266702 — Accepted, Python3
#
# My thinking: a special substring is one repeated letter, so the
# answer is decided per letter by its three longest runs. From the
# longest run I can take a substring of length run - 2 (three copies
# inside one run); from the top two runs I can take
# min(longest - 1, second); and from the top three runs I can take
# the third run's full length. The best of these over all letters
# is the answer, or -1 when nothing reaches even length 1.

class Solution:
    def maximumLength(self, s: str) -> int:
        runs = [[] for _ in range(26)]
        i, n = 0, len(s)
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            runs[ord(s[i]) - 97].append(j - i)
            i = j
        ans = -1
        for lst in runs:
            if not lst:
                continue
            lst.sort(reverse=True)
            l1 = lst[0]
            if l1 >= 3:
                ans = max(ans, l1 - 2)
            if len(lst) >= 2:
                ans = max(ans, min(l1 - 1, lst[1]))
            if len(lst) >= 3:
                ans = max(ans, lst[2])
        return ans if ans > 0 else -1
