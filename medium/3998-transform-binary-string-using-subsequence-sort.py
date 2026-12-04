# LeetCode 3998. Transform Binary String Using Subsequence Sort — Medium
# https://leetcode.com/problems/transform-binary-string-using-subsequence-sort/
# Submission 2209168362 — Accepted, Python3
#
# My thinking: the target string must have the same number of '1's
# as s, and after sorting any subsequence the result is reachable
# exactly when every prefix of the result has no more '1's than
# the same prefix of s (the '1's can only be pushed right). So for
# each pattern I must place the needed number of '1's into its '?'
# slots so that the prefix condition holds everywhere. Putting the
# '1's on the rightmost '?' positions keeps every prefix as small
# as possible, which is the best chance of satisfying the condition
# — if even that fails, no placement works. I then check the prefix
# counts once and answer true or false.
from typing import List


class Solution:
    def transformStr(self, s: str, strs: List[str]) -> List[bool]:
        n = len(s)
        k = s.count('1')
        # Prefix count of '1's in s.
        pref_s = [0] * (n + 1)
        for i, ch in enumerate(s):
            pref_s[i + 1] = pref_s[i] + (ch == '1')
        ans = []
        for pat in strs:
            ones = pat.count('1')
            qpos = [i for i, ch in enumerate(pat) if ch == '?']
            need = k - ones
            if need < 0 or need > len(qpos):
                ans.append(False)
                continue
            # Assign '1' to the rightmost `need` '?' positions: this
            # minimizes the number of ones in every prefix.
            t = list(pat)
            for i in qpos[len(qpos) - need:]:
                t[i] = '1'
            ok = True
            ones_t = 0
            for i in range(n):
                if t[i] == '1':
                    ones_t += 1
                if ones_t > pref_s[i + 1]:
                    ok = False
                    break
            ans.append(ok)
        return ans
