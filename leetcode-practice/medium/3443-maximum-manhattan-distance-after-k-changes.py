# LeetCode 3443. Maximum Manhattan Distance After K Changes — Medium
# https://leetcode.com/problems/maximum-manhattan-distance-after-k-changes/
# Submission 2207385436 — Accepted, Python3

# My thinking:
# Walk the string one step at a time and look at every prefix, because
# the answer is the best distance reached at any moment, not just at
# the end. For a prefix, count how many steps went N, S, E and W: the
# distance without any changes is |E - W| + |N - S|. Each change can
# raise that distance by at most 2 — flip a step that fights the
# dominant direction into one that helps it — and the distance can
# never exceed the prefix length, so the best this prefix can do is
# min(length, raw distance + 2 * k). Take the maximum over all
# prefixes. One pass, O(n) time and O(1) space.


class Solution:
    def maxDistance(self, s: str, k: int) -> int:
        n = s_count = e = w = 0
        best = 0
        for i, ch in enumerate(s, start=1):
            if ch == "N":
                n += 1
            elif ch == "S":
                s_count += 1
            elif ch == "E":
                e += 1
            else:
                w += 1
            raw = abs(e - w) + abs(n - s_count)
            best = max(best, min(i, raw + 2 * k))
        return best
