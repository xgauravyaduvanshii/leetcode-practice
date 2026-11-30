// LeetCode 3132. Find the Integer Added to Array II — Medium
// https://leetcode.com/problems/find-the-integer-added-to-array-ii/
// Submission 2206719846 — Accepted, Java
//
// My thinking: same idea as the Python version — after sorting,
// nums2[0] must come from one of the first three elements of
// nums1 (at most two are removed), so try each candidate shift
// in increasing order and keep the first whose two-pointer check
// matches with at most two skips.

import java.util.Arrays;

class Solution {
    public int minimumAddedInteger(int[] nums1, int[] nums2) {
        Arrays.sort(nums1);
        Arrays.sort(nums2);
        int[] cand = new int[]{nums2[0] - nums1[0], nums2[0] - nums1[1], nums2[0] - nums1[2]};
        Arrays.sort(cand);
        for (int x : cand) {
            if (can(nums1, nums2, x)) {
                return x;
            }
        }
        return cand[0];
    }

    private boolean can(int[] nums1, int[] nums2, int x) {
        int j = 0;
        int skipped = 0;
        for (int v : nums1) {
            if (j < nums2.length && v + x == nums2[j]) {
                j++;
            } else {
                skipped++;
                if (skipped > 2) {
                    return false;
                }
            }
        }
        return j == nums2.length;
    }
}
