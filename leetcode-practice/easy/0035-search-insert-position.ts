// LeetCode 35. Search Insert Position — Easy
// https://leetcode.com/problems/search-insert-position/
// Submission 2213261071 — Accepted, TypeScript

// My thinking: Binary search for the target; when the loop ends, the
// left pointer is exactly where the target belongs.
function searchInsert(nums: number[], target: number): number {
    let left = 0;
    let right = nums.length - 1;
    while (left <= right) {
        const mid = Math.floor((left + right) / 2);
        if (nums[mid] === target) {
            return mid;
        } else if (nums[mid] < target) {
            left = mid + 1;
        } else {
            right = mid - 1;
        }
    }
    return left;
}
