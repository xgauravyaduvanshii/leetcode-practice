# LeetCode 4022. K-th Digit in Infinite String — Medium
# https://leetcode.com/problems/k-th-digit-in-infinite-string/
# Submission 2209289069 — Accepted, Python3
#
# My thinking: the string is built block by block, where block b
# holds the integers 10*b through 10*b + 9 in increasing order when
# b is even and decreasing order when b is odd. total(x) counts how
# many digits the integers 1..x contribute, so total(10*b + 9) is
# the number of digits up to the end of block b. That is monotone
# in b, so I binary search the first block whose end reaches k.
# Inside that block, the position tells me which integer it is
# (counting from the low end for even b, from the high end for odd
# b) and which digit of that integer to take.
class Solution:
    def kthDigit(self, k: int) -> int:
        def total(x): return sum((min(x, 10 ** d - 1) - 10 ** (d - 1) + 1) * d for d in range(1, 19) if 10 ** (d - 1) <= x)
        if k <= 9: return k
        lo = 0
        hi = k
        while lo < hi: mid = (lo + hi) // 2; hi = mid if total(10 * mid + 9) >= k else hi; lo = mid + 1 if total(10 * mid + 9) < k else lo
        b = lo
        prev = total(10 * (b - 1) + 9) if b > 0 else 0
        pos = k - prev
        d = len(str(10 * b))
        idx = (pos - 1) // d
        num = 10 * b + idx if b % 2 == 0 else 10 * b + 9 - idx
        return int(str(num)[(pos - 1) % d])
