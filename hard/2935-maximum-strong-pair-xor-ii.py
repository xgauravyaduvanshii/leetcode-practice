# LeetCode 2935. Maximum Strong Pair XOR II — Hard
# https://leetcode.com/problems/maximum-strong-pair-xor-ii/
# Submission 2211275004 — Accepted, Python3
#
# My thinking: a strong pair satisfies y <= 2x, so I
# sort the numbers and slide a window holding every
# value that can pair with the current one. A binary
# trie over the window gives the largest XOR against
# each number, and I keep the best.

from typing import List


class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        nums.sort()
        nxt0 = [-1]
        nxt1 = [-1]
        cnt = [0]
        def add(x, delta):
            node = 0
            cnt[node] += delta
            for b in range(19, -1, -1):
                bit = (x >> b) & 1
                if bit == 0:
                    child = nxt0[node]
                    if child == -1:
                        child = len(cnt)
                        nxt0[node] = child
                        nxt0.append(-1)
                        nxt1.append(-1)
                        cnt.append(0)
                    node = child
                else:
                    child = nxt1[node]
                    if child == -1:
                        child = len(cnt)
                        nxt1[node] = child
                        nxt0.append(-1)
                        nxt1.append(-1)
                        cnt.append(0)
                    node = child
                cnt[node] += delta
        def query(x):
            node = 0
            res = 0
            for b in range(19, -1, -1):
                bit = (x >> b) & 1
                if bit == 0:
                    child = nxt1[node]
                    if child != -1 and cnt[child] > 0:
                        res |= (1 << b)
                        node = child
                    else:
                        node = nxt0[node]
                else:
                    child = nxt0[node]
                    if child != -1 and cnt[child] > 0:
                        res |= (1 << b)
                        node = child
                    else:
                        node = nxt1[node]
                if node == -1:
                    break
            return res
        ans = 0
        l = 0
        for r, y in enumerate(nums):
            while y > 2 * nums[l]:
                add(nums[l], -1)
                l += 1
            if cnt[0] > 0:
                v = query(y)
                if v > ans:
                    ans = v
            add(y, 1)
        return ans
