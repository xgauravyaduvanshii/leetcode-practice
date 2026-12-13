# LeetCode 3458. Select K Disjoint Special Substrings — Medium
# https://leetcode.com/problems/select-k-disjoint-special-substrings/
# Submission 2207420782 — Accepted, Python3

# My thinking:
# A substring is special when every character inside it appears nowhere
# outside it, and it is not the whole string. For a fixed start i, the
# smallest substring starting at i that can be special is forced: it must
# stretch to the last occurrence of every character it contains. I expand
# the end to the last occurrence of each character I meet, and I also
# check the trap an earlier attempt fell into — if any character inside
# has its FIRST occurrence before i, it also appears outside the
# substring, so the interval is not special and I throw it away. (That
# was the Wrong Answer in submission 2207417460: it only stretched the
# end to last occurrences and counted intervals holding a character that
# also appears before the start.) A longer special substring starting at
# the same i ends later, so it can never beat the smallest one for
# packing disjoint pieces. Then it is plain interval scheduling: sort
# the special intervals by their end and greedily take each one that
# starts after the last one taken. That gives the most disjoint special
# substrings, and I answer whether that count reaches k.


class Solution:
    def maxSubstringLength(self, s: str, k: int) -> bool:
        n = len(s)
        first = {}
        last = {}
        for i, ch in enumerate(s):
            if ch not in first:
                first[ch] = i
            last[ch] = i

        # Smallest candidate special substring for each start.
        intervals = []
        for i in range(n):
            end = last[s[i]]
            j = i
            ok = True
            while j <= end:
                # The trap: a character whose first occurrence is before
                # i also appears outside this substring, so it is not
                # special however far the end stretches.
                if first[s[j]] < i:
                    ok = False
                    break
                end = max(end, last[s[j]])
                j += 1
            if ok and not (i == 0 and end == n - 1):
                intervals.append((i, end))

        # Greedy by earliest finishing end: most disjoint intervals.
        intervals.sort(key=lambda t: t[1])
        count = 0
        prev_end = -1
        for a, b in intervals:
            if a > prev_end:
                count += 1
                prev_end = b
                if count >= k:
                    return True
        return count >= k
