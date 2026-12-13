# LeetCode 2949. Count Beautiful Substrings II — Hard
# https://leetcode.com/problems/count-beautiful-substrings-ii/
# Submission 2211277509 — Accepted, Python3
#
# My thinking: a beautiful substring has equal vowels
# and consonants, so its vowel-minus-consonant balance is
# zero, and its length must be a multiple of twice the
# square-free part of k. I count equal (balance, position
# mod 2g) pairs as I scan.

class Solution:
    def beautifulSubstrings(self, s: str, k: int) -> int:
        temp = k
        g = 1
        p = 2
        while p * p <= temp:
            e = 0
            while temp % p == 0:
                temp //= p
                e += 1
            if e:
                g *= p ** ((e + 1) // 2)
            p += 1 if p == 2 else 2
        if temp > 1:
            g *= temp
        mod = 2 * g
        vowels = set('aeiou')
        cnt = {(0, 0): 1}
        diff = 0
        ans = 0
        for i, ch in enumerate(s, 1):
            diff += 1 if ch in vowels else -1
            key = (diff, i % mod)
            ans += cnt.get(key, 0)
            cnt[key] = cnt.get(key, 0) + 1
        return ans
