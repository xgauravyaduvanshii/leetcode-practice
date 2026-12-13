# LeetCode 4142. Smallest Balanced Split Queries — Hard
# https://leetcode.com/problems/smallest-balanced-split-queries/
# Submission 2215935555 — Accepted, Python3
#
# My thinking: for one query only the letters in its
# range matter. A split i is balanced exactly when
# the count of range letters that have started (first
# occurrence <= i) plus the count that have finished
# (last occurrence <= i) equals the number of range
# letters present at all — so if I collect the first
# and last positions of those letters as events, the
# answer is the T-th smallest event, where T is the
# number of present letters, provided the next event
# is strictly later (otherwise the count jumps over
# T and no split works). With no letter present the
# split is balanced at 0.

class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n = len(s)
        first = [n] * 26
        last = [-1] * 26
        for i, ch in enumerate(s):
            o = ord(ch) - 97
            if first[o] == n:
                first[o] = i
            last[o] = i
        ans = []
        for q in queries:
            c = ord(q[0]) - 97
            d = ord(q[1]) - 97
            events = []
            t = 0
            for o in range(c, d + 1):
                if last[o] >= 0:
                    t += 1
                    events.append(first[o])
                    events.append(last[o])
            if t == 0:
                ans.append(0)
                continue
            events.sort()
            if events[t - 1] < events[t]:
                ans.append(events[t - 1])
            else:
                ans.append(-1)
        return ans
