// LeetCode 26. Remove Duplicates from Sorted Array — Easy
// https://leetcode.com/problems/remove-duplicates-from-sorted-array/
// Submission 2213251059 — Accepted, TypeScript

// My thinking: because the array is sorted, duplicates sit next to each
// other, so I keep one write pointer and only copy a value forward when
// it differs from the last value I kept.
function removeDuplicates(nums: number[]): number {
    if (nums.length === 0) return 0;
    let k = 1;
    for (let i = 1; i < nums.length; i++) {
        if (nums[i] !== nums[k - 1]) {
            nums[k] = nums[i];
            k++;
        }
    }
    return k;
}
