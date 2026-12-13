# LeetCode 3714. Longest Balanced Substring II — Medium
# https://leetcode.com/problems/longest-balanced-substring-ii/
# Submission 2211419393 — Accepted, Python3
#
# My thinking: three cases — one letter (longest run), two
# letters (a prefix-difference hashmap per pair), three
# letters (a hashmap on the two count differences). I take
# the best length across all three.

class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        ans = 1
        run = 1
        for i in range(1, n):
            if s[i] == s[i - 1]:
                run += 1
            else:
                run = 1
            ans = max(ans, run)
        for first_char, second_char in [('a', 'b'), ('a', 'c'), ('b', 'c')]:
            diff = 0
            first_seen = {0: 0}
            for i, ch in enumerate(s):
                if ch != first_char and ch != second_char:
                    diff = 0
                    first_seen = {0: i + 1}
                    continue
                diff += 1 if ch == first_char else -1
                if diff in first_seen:
                    ans = max(ans, i + 1 - first_seen[diff])
                else:
                    first_seen[diff] = i + 1
        count_a = 0
        count_b = 0
        count_c = 0
        first_seen = {(0, 0): 0}
        for i, ch in enumerate(s):
            if ch == 'a':
                count_a += 1
            elif ch == 'b':
                count_b += 1
            else:
                count_c += 1
            key = (count_b - count_a, count_c - count_a)
            if key in first_seen:
                ans = max(ans, i + 1 - first_seen[key])
            else:
                first_seen[key] = i + 1
        return ans
