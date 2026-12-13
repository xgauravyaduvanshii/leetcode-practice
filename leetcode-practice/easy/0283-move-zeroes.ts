// LeetCode 283. Move Zeroes — Easy
// https://leetcode.com/problems/move-zeroes/
// Submission 2213367261 — Accepted, TypeScript

// My thinking: Sweep the non-zero numbers forward in order into the front
// of the array, then fill the remaining tail with zeroes.
function moveZeroes(nums: number[]): void {
    let insertPos = 0;
    for (let i = 0; i < nums.length; i++) {
        if (nums[i] !== 0) {
            nums[insertPos] = nums[i];
            insertPos++;
        }
    }
    while (insertPos < nums.length) {
        nums[insertPos] = 0;
        insertPos++;
    }
}
