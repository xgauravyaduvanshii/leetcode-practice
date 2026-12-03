# LeetCode 3848. Check Digitorial Permutation — Medium
# https://leetcode.com/problems/check-digitorial-permutation/
# Submission 2208729502 — Accepted, Python3 (1999/1999)
#
# My thinking: rearranging the digits never changes the sum of the
# factorials of the digits, so every permutation of n has the same
# digit-factorial sum S. A permutation can be digitorial only when
# the number it forms equals S — and since S is fixed, that happens
# exactly when the digits of S are the same multiset as the digits
# of n. So I compute S, sort the digits of S and of n, and compare
# them. Sorting the digits also handles the no-leading-zero rule:
# S written out as a number never starts with zero, so if its
# digits match n's digits, that arrangement of n's digits is a
# valid permutation equal to S.
class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        fact = [1, 1, 2, 6, 24, 120, 720, 5040, 40320, 362880]
        total = sum(fact[int(d)] for d in str(n))
        return sorted(str(total)) == sorted(str(n))
