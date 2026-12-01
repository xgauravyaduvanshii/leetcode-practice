# LeetCode 3433. Count Mentions Per User — Medium
# https://leetcode.com/problems/count-mentions-per-user/
# Submission 2207358044 — Accepted, Python3

# My thinking:
# Events must be handled in time order, and a status change at a given
# timestamp is processed before any message at that same timestamp, so
# I sort by (timestamp, OFFLINE before MESSAGE). Each user is offline
# from their OFFLINE event until 60 time units later, so I record the
# moment they come back online and treat them as offline while the
# current time is before it. Then a message is counted directly: ALL
# adds one to everyone, HERE adds one to everyone currently online,
# and each "id<number>" token adds one to that user, duplicates
# included, because a user mentioned twice in one message counts twice.

from typing import List


class Solution:
    def countMentions(self, numberOfUsers: int, events: List[List[str]]) -> List[int]:
        ordered = sorted(
            events, key=lambda e: (int(e[1]), 0 if e[0] == "OFFLINE" else 1)
        )
        mentions = [0] * numberOfUsers
        # online_at[i]: the user is offline while now < online_at[i].
        online_at = [0] * numberOfUsers
        for kind, ts, payload in ordered:
            t = int(ts)
            if kind == "OFFLINE":
                online_at[int(payload)] = t + 60
            elif payload == "ALL":
                for i in range(numberOfUsers):
                    mentions[i] += 1
            elif payload == "HERE":
                for i in range(numberOfUsers):
                    if t >= online_at[i]:
                        mentions[i] += 1
            else:
                for token in payload.split():
                    mentions[int(token[2:])] += 1
        return mentions
