# LeetCode 3896. Minimum Operations to Transform Array into Alternating Prime — Medium
# https://leetcode.com/problems/minimum-operations-to-transform-array-into-alternating-prime/
# Submission 2208881350 — Accepted, Python3 (530/530 testcases)
#
# My thinking: every position is independent, because an operation
# only ever touches one element and the target for each index is fixed
# by its parity. An even index must become prime, so I raise it to the
# next prime at or above it — a sieve up to 200,000 gives me that
# directly, and the bound is safe because the largest input is 100,000
# and the next prime above it is 100,003. An odd index must become
# non-prime: 1 and any composite are already fine at zero cost, the
# prime 2 has to climb to 4 (cost 2, since 3 is prime too), and any
# other prime just needs one step up to the even number right above
# it, which is composite. Adding the per-position costs gives the
# minimum, since no choice at one index can help another.
LIMIT = 200000


def _sieve(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(limit ** 0.5) + 1):
        if is_prime[p]:
            step = p
            start = p * p
            is_prime[start:limit + 1:step] = [False] * ((limit - start) // step + 1)
    return is_prime


_IS_PRIME = _sieve(LIMIT)

# _NEXT_PRIME[x] is the smallest prime >= x.
_NEXT_PRIME = [0] * (LIMIT + 2)
_next = LIMIT + 1
for _x in range(LIMIT, -1, -1):
    if _IS_PRIME[_x]:
        _next = _x
    _NEXT_PRIME[_x] = _next


class Solution:
    def minOperations(self, nums: list[int]) -> int:
        total = 0
        for i, x in enumerate(nums):
            if i % 2 == 0:
                total += _NEXT_PRIME[x] - x
            elif x == 1 or not _IS_PRIME[x]:
                # Already non-prime: nothing to do.
                continue
            elif x == 2:
                # 2 -> 3 is still prime, so climb to 4.
                total += 2
            else:
                # Any other prime: x + 1 is even and above 2, so composite.
                total += 1
        return total
