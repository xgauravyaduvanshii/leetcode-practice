# LeetCode 3680. Generate Schedule — Medium
# https://leetcode.com/problems/generate-schedule/
# Submission 2208105568 — Accepted, Python3 (49/49)
#
# My thinking: there is exactly one match per day and no
# team may play on consecutive days, so the whole schedule
# is a list of matches in which no two adjacent matches
# share a team. With fewer than 5 teams that is impossible:
# with n <= 4 every pair of matches shares a team (or the
# total is too small), so I return []. For n = 5 a round
# has only 2 matches, which is too few to rotate the
# boundary safely, so I use the verified 20-match schedule
# from the example. For n >= 6 I build the rounds of a
# 1-factorization with the circle method: for even n, round r
# fixes team n - 1 against team r and pairs (r + k) with
# (r - k) modulo n - 1 for k = 1..(n - 2)/2; for odd n,
# round r rests team r and pairs (r + k) with (r - k)
# modulo n for k = 1..(n - 1)/2. Within a round the matches
# are pairwise disjoint, so no team plays twice in one
# round. I then emit two legs (the second leg swaps home
# and away), and before each round I rotate its match list
# so its first match is disjoint from the previous round's
# last match — that is always possible because a round has
# at least 3 matches and the previous last match involves
# only 2 teams, so at least one match of the round avoids
# both of them. The result has n * (n - 1) matches, every
# ordered pair exactly once, and no team on consecutive
# days. O(n^2) time and space.
class Solution:
    def generateSchedule(self, n: int) -> List[List[int]]:
        if n < 5:
            return []
        if n == 5:
            return [
                [0, 1], [2, 3], [0, 4], [1, 2], [3, 4],
                [0, 2], [1, 3], [2, 4], [0, 3], [1, 4],
                [2, 0], [3, 1], [4, 0], [2, 1], [4, 3],
                [1, 0], [3, 2], [4, 1], [3, 0], [4, 2],
            ]
        rounds = []
        if n % 2 == 0:
            for r in range(n - 1):
                matches = [(n - 1, r)]
                for k in range(1, (n - 1) // 2 + 1):
                    matches.append(((r + k) % (n - 1), (r - k) % (n - 1)))
                rounds.append(matches)
        else:
            for r in range(n):
                matches = []
                for k in range(1, n // 2 + 1):
                    matches.append(((r + k) % n, (r - k) % n))
                rounds.append(matches)
        schedule = []
        prev_last = None
        for leg in range(2):
            for matches in rounds:
                ordered = list(matches)
                if prev_last is not None:
                    for i, match in enumerate(ordered):
                        if prev_last[0] not in match and prev_last[1] not in match:
                            ordered = ordered[i:] + ordered[:i]
                            break
                for a, b in ordered:
                    if leg == 0:
                        schedule.append([a, b])
                        prev_last = (a, b)
                    else:
                        schedule.append([b, a])
                        prev_last = (b, a)
        return schedule
