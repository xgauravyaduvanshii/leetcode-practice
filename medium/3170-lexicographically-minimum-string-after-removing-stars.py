# LeetCode 3170. Lexicographically Minimum String After Removing Stars — Medium
# https://leetcode.com/problems/lexicographically-minimum-string-after-removing-stars/
# Submission 2206749219 — Accepted, Python3
#
# My thinking: each '*' deletes one earlier letter — the
# smallest letter still present, and among those the rightmost
# one (closest to the star). Keep the surviving letters in a
# list, per-letter position stacks, and per-letter counts; a '*'
# scans the 26 letters for the first non-empty one and blanks
# its latest position. Letters never move, so joining the
# non-blanked slots at the end gives the answer.


class Solution:
    def clearStars(self, s: str) -> str:
        st = []
        pos = [[] for _ in range(26)]
        cnt = [0] * 26
        for ch in s:
            if ch == "*":
                for c in range(26):
                    if cnt[c]:
                        cnt[c] -= 1
                        st[pos[c].pop()] = ""
                        break
            else:
                pos[ord(ch) - 97].append(len(st))
                cnt[ord(ch) - 97] += 1
                st.append(ch)
        return "".join(st)
