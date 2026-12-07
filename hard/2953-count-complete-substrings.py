# LeetCode 2953. Count Complete Substrings — Hard
# https://leetcode.com/problems/count-complete-substrings/
# Submission 2211279789 — Accepted, Python3
#
# My thinking: adjacent letters may differ by at most 2,
# so I cut the word into such segments first. Inside a
# segment I try every possible number of distinct letters
# d, sliding a window of length k*d and tracking how many
# letters are off the exact count k.

class Solution:
    def countCompleteSubstrings(self, word: str, k: int) -> int:
        a = [ord(ch) - 97 for ch in word]
        n = len(a)
        ans = 0
        start = 0
        segments = []
        for i in range(1, n):
            if abs(a[i] - a[i - 1]) > 2:
                segments.append(a[start:i])
                start = i
        segments.append(a[start:])
        for arr in segments:
            m = len(arr)
            if m < k:
                continue
            dmax = min(len(set(arr)), m // k, 26)
            for d in range(1, dmax + 1):
                L = k * d
                freq = [0] * 26
                bad = 0
                for i in range(L):
                    c = arr[i]
                    f = freq[c]
                    if f == 0:
                        if k != 1:
                            bad += 1
                    elif f == k - 1:
                        bad -= 1
                    elif f == k:
                        bad += 1
                    freq[c] = f + 1
                if bad == 0:
                    ans += 1
                for i in range(L, m):
                    out = arr[i - L]
                    f = freq[out]
                    if f == 1:
                        if k != 1:
                            bad -= 1
                    elif f == k:
                        bad += 1
                    elif f == k + 1:
                        bad -= 1
                    freq[out] = f - 1
                    c = arr[i]
                    f = freq[c]
                    if f == 0:
                        if k != 1:
                            bad += 1
                    elif f == k - 1:
                        bad -= 1
                    elif f == k:
                        bad += 1
                    freq[c] = f + 1
                    if bad == 0:
                        ans += 1
        return ans
