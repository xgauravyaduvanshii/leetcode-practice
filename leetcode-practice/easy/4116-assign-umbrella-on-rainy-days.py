# LeetCode 4116. Assign Umbrella on Rainy Days — Easy
# https://leetcode.com/problems/assign-umbrella-on-rainy-days/
# Submission 2209666665 — Accepted, Python3 (999/999 testcases)
#
# My thinking: Alice needs the umbrella only on a rainy day that is
# followed by another rainy day, while Bob needs it on every rainy
# day. If only Bob needs it he gets it; if both need it, the one who
# has received it fewer times so far gets it, with Alice winning a
# tie; if neither needs it, nobody gets it. One left-to-right pass
# keeping both counts is all it takes.
class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        answer = []
        alice = 0
        bob = 0
        for i, day in enumerate(rain):
            alice_needs = day == 1 and i + 1 < len(rain) and rain[i + 1] == 1
            bob_needs = day == 1
            if alice_needs and bob_needs:
                if alice <= bob:
                    answer.append("Alice")
                    alice += 1
                else:
                    answer.append("Bob")
                    bob += 1
            elif bob_needs:
                answer.append("Bob")
                bob += 1
            else:
                answer.append("None")
        return answer
