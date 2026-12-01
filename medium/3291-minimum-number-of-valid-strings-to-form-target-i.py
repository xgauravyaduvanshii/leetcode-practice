# LeetCode 3291. Minimum Number of Valid Strings to Form Target I — Medium
# https://leetcode.com/problems/minimum-number-of-valid-strings-to-form-target-i/
# Submission 2207069609 — Accepted, Python3

# My thinking:
# A valid string is a prefix of some word, so I build a trie of all the
# words and walk it along the target. dp[i] is the fewest valid strings
# needed to form target[i:]; from position i I follow the trie as far as
# the target matches, and every prefix that ends at j gives the option
# 1 + dp[j+1]. Scanning i from the end fills the table, and dp[0] is the
# answer (-1 when the target cannot be covered at all).

from typing import List


class Solution:
    def minValidStrings(self, words: List[str], target: str) -> int:
        trie = [{}]
        for w in words:
            node = 0
            for ch in w:
                nxt = trie[node].get(ch)
                if nxt is None:
                    nxt = len(trie)
                    trie[node][ch] = nxt
                    trie.append({})
                node = nxt
        n = len(target)
        INF = float("inf")
        dp = [INF] * (n + 1)
        dp[n] = 0
        for i in range(n - 1, -1, -1):
            node = 0
            for j in range(i, n):
                node = trie[node].get(target[j])
                if node is None:
                    break
                if dp[j + 1] != INF:
                    dp[i] = min(dp[i], dp[j + 1] + 1)
        return -1 if dp[0] == INF else dp[0]
