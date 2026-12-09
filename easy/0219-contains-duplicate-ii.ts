// LeetCode 219. Contains Duplicate II — Easy
// https://leetcode.com/problems/contains-duplicate-ii/
// Submission 2213333576 — Accepted, TypeScript

// My thinking: Remember the last index of each number and return true
// when the same number appears again within distance k.
function containsNearbyDuplicate(nums: number[], k: number): boolean {
    const lastIndex = new Map<number, number>();
    for (let i = 0; i < nums.length; i++) {
        if (lastIndex.has(nums[i]) && i - lastIndex.get(nums[i])! <= k) {
            return true;
        }
        lastIndex.set(nums[i], i);
    }
    return false;
}
