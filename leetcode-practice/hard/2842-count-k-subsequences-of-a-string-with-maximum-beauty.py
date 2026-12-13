# LeetCode 2842. Count K-Subsequences of a String With Maximum Beauty — Hard
# https://leetcode.com/problems/count-k-subsequences-of-a-string-with-maximum-beauty/
# Submission 2211253884 — Accepted, Python3
#
# My thinking: I take the k most frequent letters for
# the maximum beauty. The count is the product over the
# chosen frequency groups of the combinations of picking
# which letters to use, times each frequency raised to
# how many of its letters are taken.

class Solution:
    def countKSubsequencesWithMaxBeauty(self, s: str, k: int) -> int:
        MOD = 10 ** 9 + 7
        from collections import Counter
        import math
        freq = Counter(s)
        if k > len(freq):
            return 0
        cnt = Counter(freq.values())
        ans = 1
        rem = k
        for x in sorted(cnt, reverse=True):
            if rem == 0:
                break
            take = min(rem, cnt[x])
            ans = ans * math.comb(cnt[x], take) % MOD
            ans = ans * pow(x, take, MOD) % MOD
            rem -= take
        return ans
