// LeetCode 3026. Maximum Good Subarray Sum — Medium
// https://leetcode.com/problems/maximum-good-subarray-sum/
// Submission 2206378839 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — a good subarray
// ending at j has sum pref[j] minus the smallest prefix sum seen
// before an index holding nums[j] - k or nums[j] + k, so I keep the
// best prefix per value in a map and update it after each step.
// When k is 0 a single-element subarray is good too, so the best
// single element is also a candidate.
function maximumSubarraySum(nums: number[], k: number): number {
    const best = new Map<number, number>();
    let pref = 0;
    let ans: number | null = null;
    for (const v of nums) {
        pref += v;
        for (const target of [v - k, v + k]) {
            if (best.has(target)) {
                const cand = pref - best.get(target)!;
                ans = ans === null ? cand : Math.max(ans, cand);
            }
        }
        const before = pref - v;
        if (!best.has(v) || before < best.get(v)!) best.set(v, before);
    }
    if (k === 0) {
        const single = Math.max(...nums);
        ans = ans === null ? single : Math.max(ans, single);
    }
    return ans === null ? 0 : ans;
}
