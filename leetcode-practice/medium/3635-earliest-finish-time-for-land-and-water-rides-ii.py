# LeetCode 3635. Earliest Finish Time for Land and Water Rides II — Medium
# https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-ii/
# Submission 2208000362 — Accepted, Python3 (628/628)
#
# My thinking: there are only two orders to try — land first then
# water, or water first then land — and in each order the first
# ride can be any ride of its kind, started at its opening time.
# For a fixed order, sort the second rides by start time and
# precompute two helpers: the prefix minimum duration (the
# quickest second ride among those already open) and the suffix
# minimum of (start + duration) (the earliest any later-opening
# second ride can finish on its own). For a first ride finishing
# at f1, binary-search the split: second rides open by f1 can
# start at f1 and finish at f1 + the prefix minimum duration,
# while later rides finish at the suffix minimum. Take the best
# over all first rides and both orders. O((n + m) log (n + m))
# time, O(n + m) extra space.
import bisect


class Solution:
    def earliestFinishTime(
        self,
        landStartTime: List[int],
        landDuration: List[int],
        waterStartTime: List[int],
        waterDuration: List[int],
    ) -> int:
        def best_order(first_start, first_dur, second_start, second_dur):
            pairs = sorted(zip(second_start, second_dur))
            starts = [p[0] for p in pairs]
            durs = [p[1] for p in pairs]
            m = len(pairs)
            # pref[i] = shortest duration among second rides 0..i.
            pref = [0] * m
            for i, d in enumerate(durs):
                pref[i] = d if i == 0 else min(pref[i - 1], d)
            # suff[i] = earliest finish among second rides i..m-1 on their own.
            suff = [0] * m
            for i in range(m - 1, -1, -1):
                v = starts[i] + durs[i]
                suff[i] = v if i == m - 1 else min(suff[i + 1], v)
            ans = float("inf")
            for s, d in zip(first_start, first_dur):
                f1 = s + d
                # Second rides already open at f1: start at f1.
                idx = bisect.bisect_right(starts, f1) - 1
                if idx >= 0:
                    ans = min(ans, f1 + pref[idx])
                # Second rides opening after f1: finish on their own.
                idx2 = bisect.bisect_right(starts, f1)
                if idx2 < m:
                    ans = min(ans, suff[idx2])
            return ans

        return min(
            best_order(landStartTime, landDuration, waterStartTime, waterDuration),
            best_order(waterStartTime, waterDuration, landStartTime, landDuration),
        )
