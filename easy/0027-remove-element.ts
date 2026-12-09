// LeetCode 27. Remove Element — Easy
// https://leetcode.com/problems/remove-element/
// Submission 2213253621 — Accepted, TypeScript

// My thinking: I scan the array once and copy every value that is not
// the target into the front, keeping a count of how many I kept, which
// is the new length.
function removeElement(nums: number[], val: number): number {
    let k = 0;
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] !== val) {
            nums[k] = nums[i];
            k++;
        }
    }
    return k;
}
