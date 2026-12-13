// LeetCode 3818. Minimum Prefix Removal to Make Array Strictly Increasing — Medium
// https://leetcode.com/problems/minimum-prefix-removal-to-make-array-strictly-increasing/
// Submission 2208577619 — Accepted, TypeScript (714/714)
//
// My thinking: the part that stays must be a strictly increasing
// suffix, and I want it as long as possible, so I scan from the right
// for the longest strictly increasing suffix. The first place where
// the order breaks (nums[i] >= nums[i+1]) forces everything up to and
// including i to be removed — anything shorter would still contain
// that bad pair. If no pair breaks, nothing needs removing.
function minimumPrefixLength(nums: number[]): number {
    for (let i = nums.length - 2; i >= 0; i--) {
        if (nums[i] >= nums[i + 1]) {
            return i + 1;
        }
    }
    return 0;
}
