// 3255. Find the Power of K-Size Subarrays II (Medium)
// https://leetcode.com/problems/find-the-power-of-k-size-subarrays-ii/
// Submission 2206961257 -- Accepted, TypeScript

function resultsArray(nums: number[], k: number): number[] {
    // My thinking:
    // Same single pass as the Python version: keep the length of the current
    // run of steps that rise by exactly one, and once k elements have been
    // seen, the window ending here is good exactly when that run is at least
    // k long, with power nums[i]; otherwise -1.
    const ans: number[] = [];
    let run = 1;
    for (let i = 0; i < nums.length; i++) {
        if (i > 0) {
            run = nums[i] === nums[i - 1] + 1 ? run + 1 : 1;
        }
        if (i >= k - 1) {
            ans.push(run >= k ? nums[i] : -1);
        }
    }
    return ans;
}
