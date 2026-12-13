# LeetCode 2851. String Transformation — Hard
# https://leetcode.com/problems/string-transformation/
# Submission 2211256715 — Accepted, Python3
#
# My thinking: KMP finds every rotation of s that equals
# t. Then a 2x2 matrix power counts the length-k
# operation sequences: from a matching shift I must move
# away, and from a non-matching shift I may land on any
# of the other rotations.

class Solution:
    def numberOfWays(self, s: str, t: str, k: int) -> int:
        MOD = 10 ** 9 + 7
        n = len(s)
        # KMP: count rotations of s equal to t. Search t in s+s, starts < n.
        pi = [0] * n
        for i in range(1, n):
            j = pi[i - 1]
            while j > 0 and t[i] != t[j]:
                j = pi[j - 1]
            if t[i] == t[j]:
                j += 1
            pi[i] = j
        cnt = 0
        cnt0 = 0
        text = s + s
        j = 0
        for i in range(2 * n - 1):
            while j > 0 and text[i] != t[j]:
                j = pi[j - 1]
            if text[i] == t[j]:
                j += 1
            if j == n:
                start = i - n + 1
                if start < n:
                    cnt += 1
                    if start == 0:
                        cnt0 = 1
                j = pi[j - 1]
        if cnt == 0:
            return 0
        # Matrix [[0, n-1], [1, n-2]] ^ k applied to [1, 0]
        # result [a_k, b_k]: a_k = ways to shift 0, b_k = ways to shift != 0
        def mat_mul(A, B):
            return [[(A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD], [(A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD]]
        def mat_pow(M, p):
            R = [[1, 0], [0, 1]]
            while p:
                if p & 1:
                    R = mat_mul(R, M)
                M = mat_mul(M, M)
                p >>= 1
            return R
        M = [[0, n - 1], [1, n - 2]]
        P = mat_pow(M, k)
        a_k = P[0][0]
        b_k = P[1][0]
        return (cnt0 * a_k + (cnt - cnt0) * b_k) % MOD
