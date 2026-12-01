# LeetCode 3499. Maximize Active Section with Trade I — Medium
# https://leetcode.com/problems/maximize-active-section-with-trade-i/
# Submission 2207472824 — Accepted, Python3
#
# My thinking: a trade first turns one '1'-block that is surrounded by
# '0's into '0's, then turns one '0'-block surrounded by '1's into
# '1's. The best trade picks a '1'-block with a '0'-block on each side:
# zeroing it merges the two neighbouring '0'-blocks (plus the block
# itself) into one big '0'-block, and filling that whole block gains
# exactly the two neighbours' lengths — the zeroed block's own length
# cancels out, since it is lost and then regained. So the answer is
# the original number of '1's plus the largest sum of the two '0'-runs
# flanking any interior '1'-run. The '1's added at both ends make the
# edge runs look like ordinary blocks but can never be the traded
# block themselves; if there is no interior '1'-run, no trade is
# possible and the answer is just the count of '1's.
class Solution:
    def maxActiveSectionsAfterTrade(self, s: str) -> int:
        total = s.count('1')
        t = '1' + s + '1'
        runs = []
        cur = t[0]
        cnt = 1
        for ch in t[1:]:
            if ch == cur:
                cnt += 1
            else:
                runs.append((cur, cnt))
                cur, cnt = ch, 1
        runs.append((cur, cnt))
        best = 0
        for i in range(1, len(runs) - 1):
            if runs[i][0] == '1':
                best = max(best, runs[i - 1][1] + runs[i + 1][1])
        return total + best
