# LeetCode 3854. Minimum Operations to Make Array Parity Alternating — Medium
# https://leetcode.com/problems/minimum-operations-to-make-array-parity-alternating/
# Submission 2208740088 — Accepted, Python3 (1031/1031)
#
# My thinking: there are only two parity patterns — even indices
# even and odd indices odd, or the other way round. In a pattern, a
# position whose parity is already right stays fixed, because moving
# it would only add operations; a position with the wrong parity
# must move by an odd amount, so exactly once, by +1 or -1, in a
# minimum-operations solution. So the operation count of a pattern
# is just its number of wrong-parity positions, and the only freedom
# is which way each wrong position moves. The fixed positions span
# [lo, hi]; each wrong position should move towards that span — if
# one of its two moves lands inside the span it costs nothing, if
# the value sits below the span move up, if above move down — since
# any move away from the span can only widen the final range. The
# one exception is when every fixed value is the same number F and
# a wrong position also holds F: its two moves, F - 1 and F + 1,
# are not decided independently, because whether going down is free
# depends on how far the other moves already pull the range. Those
# tied positions are decided jointly by comparing all-down, all-up,
# and (with two or more of them) mixed. (If
# a pattern has no correct-parity position at all, there is no fixed
# span to aim at, so I skip it: the other pattern then has at least
# one correct position and strictly fewer operations.) I take the
# pattern with fewer operations, breaking ties by the smaller range.
class Solution:
    def makeParityAlternating(self, nums: List[int]) -> List[int]:
        best_ops = None
        best_span = None
        for start_even in (True, False):
            fixed = []
            wrong = []
            for i, v in enumerate(nums):
                want_even = (i % 2 == 0) == start_even
                if (v % 2 == 0) == want_even:
                    fixed.append(v)
                else:
                    wrong.append(v)
            if not fixed:
                continue
            lo = min(fixed)
            hi = max(fixed)
            if lo == hi:
                # Every fixed value equals lo. A wrong value below lo
                # must move up and one above lo must move down, but a
                # wrong value equal to lo can go either way, and that
                # choice is not independent: if another move already
                # pulls the minimum down, going down here is free,
                # and likewise on the top. So I decide the forced
                # moves first, then take the best of all-down, all-up,
                # or mixed (mixed needs at least two tied positions).
                tied = 0
                new_lo = lo
                new_hi = hi
                for v in wrong:
                    if v == lo:
                        tied += 1
                    elif v < lo:
                        new_lo = min(new_lo, v + 1)
                    else:
                        new_hi = max(new_hi, v - 1)
                if tied == 0:
                    span = new_hi - new_lo
                else:
                    span = new_hi - min(new_lo, lo - 1)
                    span = min(span, max(new_hi, lo + 1) - new_lo)
                    if tied >= 2:
                        span = min(span, max(new_hi, lo + 1) - min(new_lo, lo - 1))
            else:
                new_lo = lo
                new_hi = hi
                for v in wrong:
                    if lo <= v - 1 <= hi:
                        choice = v - 1
                    elif lo <= v + 1 <= hi:
                        choice = v + 1
                    elif v < lo:
                        choice = v + 1
                    elif v > hi:
                        choice = v - 1
                    else:  # unreachable when lo < hi
                        choice = v + 1
                    new_lo = min(new_lo, choice)
                    new_hi = max(new_hi, choice)
                span = new_hi - new_lo
            ops = len(wrong)
            if best_ops is None or ops < best_ops or (ops == best_ops and span < best_span):
                best_ops = ops
                best_span = span
        return [best_ops, best_span]
