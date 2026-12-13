# LeetCode 3639. Minimum Time to Activate String — Medium
# https://leetcode.com/problems/minimum-time-to-activate-string/
# Submission 2208008668 — Accepted, Python3 (970/970)
#
# My thinking: at time t the first t+1 positions of order have
# been starred, so a substring is valid exactly when it touches
# at least one of them. The valid substrings are all substrings
# minus the ones lying entirely inside a maximal run of
# unstarred positions: a run of length L hides L(L+1)/2
# substrings. As t grows, more positions get starred, so the
# valid count only increases — it is monotone in t — which means
# I can binary-search the smallest t whose count reaches k.
# If even t = n-1 (every position starred, every substring
# valid) falls short, the answer is -1. O(n log n) time, O(n)
# extra space.
class Solution:
    def minTime(self, s: str, order: List[int], k: int) -> int:
        n = len(s)
        total = n * (n + 1) // 2
        if total < k:
            return -1

        def valid_count(t: int) -> int:
            starred = [False] * n
            for i in range(t + 1):
                starred[order[i]] = True
            # Substrings hidden inside maximal unstarred runs.
            hidden = 0
            run = 0
            for i in range(n):
                if starred[i]:
                    hidden += run * (run + 1) // 2
                    run = 0
                else:
                    run += 1
            hidden += run * (run + 1) // 2
            return total - hidden

        if valid_count(n - 1) < k:
            return -1
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if valid_count(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
