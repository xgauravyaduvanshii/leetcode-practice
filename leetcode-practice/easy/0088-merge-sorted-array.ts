// LeetCode 88. Merge Sorted Array — Easy
// https://leetcode.com/problems/merge-sorted-array/
// Submission 2213274813 — Accepted, TypeScript

// My thinking: Fill nums1 from the back so nothing gets overwritten,
// always taking the larger of the two remaining tails.
function merge(nums1: number[], m: number, nums2: number[], n: number): void {
    let i = m - 1;
    let j = n - 1;
    let k = m + n - 1;
    while (j >= 0) {
        if (i >= 0 && nums1[i] > nums2[j]) {
            nums1[k] = nums1[i];
            i--;
        } else {
            nums1[k] = nums2[j];
            j--;
        }
        k--;
    }
}
