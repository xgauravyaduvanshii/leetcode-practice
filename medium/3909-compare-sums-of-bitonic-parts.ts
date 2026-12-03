// LeetCode 3909. Compare Sums of Bitonic Parts — Medium
// https://leetcode.com/problems/compare-sums-of-bitonic-parts/
// Submission 2208892323 — Accepted, TypeScript (1011/1011 testcases)
//
// My thinking: same idea as the Python version — a bitonic array
// rises strictly to one peak and then falls strictly, so the peak
// is simply the largest element. I add up the ascending part from
// the start through the peak and the descending part from the peak
// to the end — the peak is counted in both, exactly as the
// statement asks. If the ascending sum is larger I return 0, if
// the descending sum is larger I return 1, and if they are equal
// I return -1. One scan to find the peak and two short sums,
// O(n) time.
function compareBitonicSums(nums: number[]): number {
    let peak = 0;
    for (let i = 1; i < nums.length; i++) {
        if (nums[i] > nums[peak]) peak = i;
    }
    let asc = 0;
    for (let i = 0; i <= peak; i++) asc += nums[i];
    let desc = 0;
    for (let i = peak; i < nums.length; i++) desc += nums[i];
    if (asc > desc) return 0;
    if (desc > asc) return 1;
    return -1;
}
