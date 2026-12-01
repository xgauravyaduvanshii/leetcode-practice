# LeetCode 3388. Count Beautiful Splits in an Array — Medium
# https://leetcode.com/problems/count-beautiful-splits-in-an-array/
# Submission 2207282710 — Accepted, Python3
#
# My thinking: a split is fixed by i (end of nums1) and j (end of nums2).
# There are two ways it can be beautiful: (A) nums1 is a prefix of nums2,
# or (B) nums2 is a prefix of nums3. I count the splits satisfying each
# condition and use inclusion-exclusion: |A| + |B| - |A and B|. For (A),
# once i works, every j from 2i+1 to n-2 works, so that is a whole range,
# not one split. For (B) I walk s = start of nums2 and t = start of nums3
# and compare the two blocks of length t-s (also needing t + (t-s) <= n,
# so the third part is at least as long as the second).
#
# The trap from my first attempt (submission 2207280849, Wrong Answer
# 376/583): I subtracted the overlap for splits satisfying (B) even when
# (A) did not hold for that i. The overlap only counts splits where BOTH
# conditions hold, so I only subtract when a_ok[i] is true and j is inside
# (A)'s range (t >= 2s). Subtracting unconditionally undercounts.
#
# I compare blocks as bytes through a memoryview, so each comparison runs
# in C and never copies the slice.

from typing import List


class Solution:
    def beautifulSplits(self, nums: List[int]) -> int:
        n = len(nums)
        data = bytes(nums)  # every value is 0..50, so it fits in one byte
        view = memoryview(data)

        # Condition (A): nums1 is a prefix of nums2.
        a_ok = [False] * n
        count_a = 0
        for i in range(n):
            # nums1 = nums[0..i]; it must fit inside nums2, i.e. 2i+2 <= n.
            if 2 * i + 2 <= n and view[0:i + 1] == view[i + 1:2 * i + 2]:
                a_ok[i] = True
                # j runs from 2i+1 (so len2 >= len1) up to n-2.
                count_a += max(0, n - 2 * i - 2)

        # Condition (B): nums2 is a prefix of nums3. s = start of nums2,
        # t = start of nums3, d = t - s = len(nums2).
        count_b = 0
        count_ab = 0
        for s in range(1, n - 1):
            top = min(n - 1, (n + s) // 2)  # t + d <= n, and t <= n-1
            for t in range(s + 1, top + 1):
                d = t - s
                if view[s:s + d] == view[t:t + d]:
                    count_b += 1
                    # Overlap: only when (A) also holds for i = s-1,
                    # which needs j >= 2i+1, i.e. t >= 2s.
                    if a_ok[s - 1] and t >= 2 * s:
                        count_ab += 1
        return count_a + count_b - count_ab
