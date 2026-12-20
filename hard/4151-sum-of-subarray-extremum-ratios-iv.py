# LeetCode 4151. Sum of Subarray Extremum Ratios IV — Hard
# https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iv/
# Submission 2220995076 — Accepted, Python3
#
# My thinking: values are distinct, so every subarray has one
# minimum element, and I add up the contribution of each
# element as the minimum of the subarrays that contain it
# without crossing a smaller element. For a small minimum I
# list the running maximums to its left and right and pair
# them up with a suffix sum. For a larger minimum the ratio
# floor(max / min) is small, so I count, for each multiple
# k of the minimum, how many of its subarrays reach a maximum
# of at least k times the minimum, using binary searches on
# range maximums to find the nearest big element on each side.

import numpy as np


class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        n = len(nums)
        a = np.array(nums, dtype=np.int64)
        L = [-1] * n
        R = [n] * n
        stack = []
        for i, x in enumerate(nums):
            while stack and nums[stack[-1]] > x:
                stack.pop()
            L[i] = stack[-1] if stack else -1
            stack.append(i)
        stack = []
        for i in range(n - 1, -1, -1):
            x = nums[i]
            while stack and nums[stack[-1]] > x:
                stack.pop()
            R[i] = stack[-1] if stack else n
            stack.append(i)
        S = 316
        total = 0
        for i, x in enumerate(nums):
            if x > S:
                continue
            left = a[L[i] + 1:i + 1][::-1]
            right = a[i:R[i]]
            lmax = np.maximum.accumulate(left)
            rmax = np.maximum.accumulate(right)
            fr = rmax // x
            suffix = np.zeros(len(fr) + 1, dtype=np.int64)
            suffix[:-1] = np.cumsum(fr[::-1])[::-1]
            cnt_le = np.searchsorted(rmax, lmax, side='right')
            contrib = (lmax // x) * cnt_le + suffix[cnt_le]
            total += int(contrib.sum())
        idx = [i for i, x in enumerate(nums) if x > S]
        if idx:
            vmax = int(a.max())
            qi = []
            qt = []
            for i in idx:
                x = nums[i]
                kmax = vmax // x
                if kmax >= 2:
                    qi.extend([i] * (kmax - 1))
                    qt.extend([k * x for k in range(2, kmax + 1)])
            for i in idx:
                total += (i - L[i]) * (R[i] - i)
            if qi:
                qi = np.array(qi, dtype=np.int64)
                qt = np.array(qt, dtype=np.int64)
                st = [a]
                j = 1
                while (1 << j) <= n:
                    prev = st[-1]
                    step = 1 << (j - 1)
                    st.append(np.maximum(prev[:-step], prev[step:]))
                    j += 1
                logs = np.zeros(n + 1, dtype=np.int64)
                for v in range(2, n + 1):
                    logs[v] = logs[v // 2] + 1

                def range_max(l, r):
                    length = r - l + 1
                    jj = logs[length]
                    out = np.zeros_like(l)
                    for lev in range(len(st)):
                        mask = jj == lev
                        if mask.any():
                            ll = l[mask]
                            rr = r[mask]
                            out[mask] = np.maximum(
                                st[lev][ll], st[lev][rr - (1 << lev) + 1])
                    return out

                lft = np.full(len(qi), -1, dtype=np.int64)
                rgt = qi.copy()
                while np.any(rgt - lft > 1):
                    mid = (lft + rgt) // 2
                    active = rgt - lft > 1
                    p = np.zeros(len(qi), dtype=bool)
                    valid = active & (mid >= 0)
                    if valid.any():
                        mx = range_max(mid[valid], qi[valid] - 1)
                        p[valid] = mx >= qt[valid]
                    lft = np.where(active & p, mid, lft)
                    rgt = np.where(active & ~p, mid, rgt)
                prev_ge = lft
                lft = qi.copy()
                rgt = np.full(len(qi), n, dtype=np.int64)
                while np.any(rgt - lft > 1):
                    mid = (lft + rgt) // 2
                    active = rgt - lft > 1
                    q = np.zeros(len(qi), dtype=bool)
                    valid = active & (mid < n)
                    if valid.any():
                        mx = range_max(qi[valid] + 1, mid[valid])
                        q[valid] = mx >= qt[valid]
                    rgt = np.where(active & q, mid, rgt)
                    lft = np.where(active & ~q, mid, lft)
                next_ge = rgt
                Li = np.array([L[i] for i in qi], dtype=np.int64)
                Ri = np.array([R[i] for i in qi], dtype=np.int64)
                prev_c = np.maximum(prev_ge, Li)
                next_c = np.minimum(next_ge, Ri)
                tot = (qi - Li) * (Ri - qi)
                bad = (qi - prev_c) * (next_c - qi)
                total += int((tot - bad).sum())
        return total
