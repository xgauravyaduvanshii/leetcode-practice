# LeetCode 3234. Count the Number of Substrings With Dominant Ones — Medium
# https://leetcode.com/problems/count-the-number-of-substrings-with-dominant-ones/
# Submission 2206942666 — Accepted, Python3
#
# My thinking: a substring has dominant ones when its ones are at
# least the square of its zeros, so a valid substring can hold at
# most sqrt(n) zeros. For each left edge I walk the zero counts
# z = 0..sqrt(n): with z = 0 the right edge can run up to the next
# zero, and with z >= 1 it must sit between the z-th and (z+1)-th
# zero after l and far enough right that the length reaches
# z^2 + z. Counting those ranges gives the answer in O(n sqrt n).


class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        n = len(s)
        zeros = [i for i, ch in enumerate(s) if ch == '0']
        m = len(zeros)
        limit = int(n ** 0.5) + 1
        ans = 0
        k = 0  # first zero at or after l
        for l in range(n):
            while k < m and zeros[k] < l:
                k += 1
            # z = 0: no zeros, every right edge up to the next zero works
            nxt = zeros[k] if k < m else n
            ans += nxt - l
            # z >= 1
            for z in range(1, limit + 1):
                if k + z - 1 >= m:
                    break
                need = l + z * z + z - 1  # smallest r with length >= z^2 + z
                if need >= n:
                    break
                lo = zeros[k + z - 1]
                if need > lo:
                    lo = need
                hi = zeros[k + z] - 1 if k + z < m else n - 1
                if hi >= lo:
                    ans += hi - lo + 1
        return ans
