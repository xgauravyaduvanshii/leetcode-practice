# LeetCode 3839. Number of Prefix Connected Groups — Medium
# https://leetcode.com/problems/number-of-prefix-connected-groups/
# Submission 2208702935 — Accepted, Python3 (1029/1029)
#
# My thinking: two words are prefix-connected exactly when their first
# k letters are identical, and "connected group" just means a set of
# words that all share the same k-length prefix — so the groups are
# simply the buckets you get by grouping words on their first k
# letters. Words shorter than k have no k-length prefix at all, so
# they cannot join any group and I ignore them. Duplicates are
# separate words, so they still count towards their bucket's size.
# I count how many words land in each prefix bucket and add up how
# many buckets hold at least two words.
from collections import Counter
from typing import List


class Solution:
    def prefixConnected(self, words: List[str], k: int) -> int:
        counts = Counter(word[:k] for word in words if len(word) >= k)
        return sum(1 for c in counts.values() if c >= 2)
