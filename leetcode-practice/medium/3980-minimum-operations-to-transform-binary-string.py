# LeetCode 3980. Minimum Operations to Transform Binary String — Medium
# https://leetcode.com/problems/minimum-operations-to-transform-binary-string/
# Submission 2209135595 — Accepted, Python3
#
# My thinking: I scan the strings left to right with a tiny dynamic
# program whose only state is whether a carry is coming into this
# position from the previous one. At each position I try flipping
# the current bit (only allowed when it is 0, since flipping a 1
# would break it) and optionally a "pair" operation that borrows
# from the next bit — that costs 1 extra when the next bit is 1
# (it becomes the carry) and 2 when it is 0 (it has to be fixed
# first). After those operations the bit either already equals the
# target, or it is 0 and I pay one more operation to flip it to 1.
# A bit that is 1 while the target is 0 can never be fixed, so that
# branch dies. The answer is the cheapest cost ending with no carry.
class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        n = len(s1)
        a = [int(ch) for ch in s1]
        b = [int(ch) for ch in s2]
        INF = 10 ** 18
        dp = [0, INF]
        for i in range(n):
            ndp = [INF, INF]
            for c in (0, 1):
                cur = dp[c]
                if cur == INF:
                    continue
                bit = a[i] ^ c
                for op1 in (0, 1):
                    if op1 and bit == 1:
                        continue
                    b1 = bit ^ op1
                    for p in (0, 1):
                        if p:
                            if i + 1 >= n or b1 == 0:
                                continue
                            if a[i + 1] == 1:
                                cost = op1 + 1
                                carry_next = 1
                            else:
                                cost = op1 + 2
                                carry_next = 0
                        else:
                            cost = op1
                            carry_next = 0
                        b2 = b1 ^ p
                        if b2 == b[i]:
                            pass
                        elif b2 == 0:
                            cost += 1
                        else:
                            continue
                        if cur + cost < ndp[carry_next]:
                            ndp[carry_next] = cur + cost
            dp = ndp
        return dp[0] if dp[0] < INF else -1
