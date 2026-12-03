# LeetCode 3900. Longest Balanced Substring After One Swap — Medium
# https://leetcode.com/problems/longest-balanced-substring-after-one-swap/
# Submission 2208885470 — Accepted, Python3 (992/992 testcases)
#
# My thinking: I turn the string into a running balance where '0'
# adds 1 and '1' subtracts 1, so a substring is balanced exactly when
# its two prefix balances match. One swap can fix a substring whose
# balance is +2 (two extra '0's) by swapping one of its '0's with a
# '1' from outside it, or a balance of -2 the mirror-image way — any
# other balance is beyond one swap's reach, and balance 0 needs no
# swap at all. For balance 0 the longest substring comes from the
# first and last occurrence of each prefix balance. For +2 and -2 I
# also need the swapped-in character to actually exist outside the
# substring, and that fails only when the substring swallows every
# '1' (or every '0') in the string. I handle that with two restricted
# scans: one that only allows substrings starting after the first such
# character, so one is guaranteed to sit on the left, and one that
# only allows substrings ending at or before the last such character,
# so one is guaranteed to sit on the right. Every fixable substring
# has its outside character on one side or the other, so the best of
# the three scans is the answer.
class Solution:
    def longestBalanced(self, s: str) -> int:
        n = len(s)
        pref = [0] * (n + 1)
        for i, ch in enumerate(s):
            pref[i + 1] = pref[i] + (1 if ch == '0' else -1)

        ans = 0
        # Balance 0: no swap needed, longest span per prefix value.
        first = {}
        for r in range(n + 1):
            if pref[r] in first:
                ans = max(ans, r - first[pref[r]])
            else:
                first[pref[r]] = r

        def longest_with_delta(delta, ch):
            first_pos = s.find(ch)
            last_pos = s.rfind(ch)
            if first_pos == -1:
                return 0
            best = 0
            # Scan A: left edge past the first ch, so a ch sits outside
            # on the left.
            seen = {}
            for r in range(n + 1):
                if r > first_pos and pref[r] not in seen:
                    seen[pref[r]] = r
                want = pref[r] - delta
                if want in seen:
                    best = max(best, r - seen[want])
            # Scan B: right edge at or before the last ch, so a ch sits
            # outside on the right.
            seen = {}
            for r in range(min(n, last_pos) + 1):
                if pref[r] not in seen:
                    seen[pref[r]] = r
                want = pref[r] - delta
                if want in seen:
                    best = max(best, r - seen[want])
            return best

        # Balance +2 needs a '1' outside; balance -2 needs a '0' outside.
        ans = max(ans, longest_with_delta(2, '1'))
        ans = max(ans, longest_with_delta(-2, '0'))
        return ans
