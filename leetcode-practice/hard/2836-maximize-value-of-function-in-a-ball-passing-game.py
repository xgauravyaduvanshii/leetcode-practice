# LeetCode 2836. Maximize Value of Function in a Ball Passing Game — Hard
# https://leetcode.com/problems/maximize-value-of-function-in-a-ball-passing-game/
# Submission 2211252900 — Accepted, Python3
#
# My thinking: I use binary lifting, where up[j][i] is
# the player reached after 2^j passes from i, and s[j][i]
# is the sum of indices collected on those passes.
# Walking k passes from every start with the lifted
# jumps gives each total, and I keep the largest.

from typing import List


class Solution:
    def getMaxFunctionValue(self, receiver: List[int], k: int) -> int:
        n = len(receiver)
        LOG = k.bit_length()
        up = [receiver[:]]
        s = [receiver[:]]
        for j in range(1, LOG):
            prev_up = up[-1]
            prev_s = s[-1]
            cur_up = [0] * n
            cur_s = [0] * n
            for i in range(n):
                mid = prev_up[i]
                cur_up[i] = prev_up[mid]
                cur_s[i] = prev_s[i] + prev_s[mid]
            up.append(cur_up)
            s.append(cur_s)
        ans = 0
        for x in range(n):
            total = x
            cur = x
            kk = k
            bit = 0
            while kk:
                if kk & 1:
                    total += s[bit][cur]
                    cur = up[bit][cur]
                kk >>= 1
                bit += 1
            if total > ans:
                ans = total
        return ans
