# LeetCode 4053. Minimum Operations to Make Every Element Palindromic — Medium
# https://leetcode.com/problems/minimum-operations-to-make-every-element-palindromic/
# Submission 2209349010 — Accepted, Python3
#
# My thinking: each operation adds or subtracts 2, so an element's
# parity never changes and it can only become a palindrome of the same
# parity — and the elements are independent, so for each x I just need
# its distance to the nearest same-parity positive palindrome, divided
# by 2. Walking from x by steps of 2 would be too slow, so I
# precompute every palindrome once: mirroring each half from 1 to
# 99999 gives both the even-length and odd-length palindromes, and I
# split them into even and odd lists. Then a binary search finds the
# nearest same-parity palindrome on either side of each x.
import bisect


def _gen_palindromes():
    pals = set()
    for half in range(1, 100000):
        s = str(half)
        pals.add(int(s + s[::-1]))
        pals.add(int(s + s[:-1][::-1]))
    return sorted(pals)


_PALS = _gen_palindromes()
_EVEN = [p for p in _PALS if p % 2 == 0]
_ODD = [p for p in _PALS if p % 2 == 1]


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        ans = 0
        for x in nums:
            lst = _EVEN if x % 2 == 0 else _ODD
            i = bisect.bisect_left(lst, x)
            best = 10 ** 18
            if i < len(lst):
                best = min(best, abs(x - lst[i]))
            if i > 0:
                best = min(best, abs(x - lst[i - 1]))
            ans += best // 2
        return ans
