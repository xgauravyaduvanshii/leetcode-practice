# LeetCode 2800. Shortest String That Contains Three Strings — Medium
# https://leetcode.com/problems/shortest-string-that-contains-three-strings/
# Submission 2205298451 — Accepted, Python3
#
# My thinking: merging two strings reuses the longest overlap
# where the first string's suffix equals the second's prefix
# (or one already contains the other). With only three
# strings, try all six orders, merge greedily in that order,
# and keep the shortest result — breaking ties by the
# lexicographically smallest string.
class Solution:
    def minimumString(self, a: str, b: str, c: str) -> str:
        def merge(x: str, y: str) -> str:
            if y in x:
                return x
            if x in y:
                return y
            for k in range(min(len(x), len(y)), 0, -1):
                if x[-k:] == y[:k]:
                    return x + y[k:]
            return x + y

        import itertools
        best = None
        for order in itertools.permutations((a, b, c)):
            s = merge(merge(order[0], order[1]), order[2])
            if best is None or (len(s), s) < (len(best), best):
                best = s
        return best
