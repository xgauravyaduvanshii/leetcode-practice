// LeetCode 3097. Shortest Subarray With OR at Least K II — Medium
// https://leetcode.com/problems/shortest-subarray-with-or-at-least-k-ii/
// Submission 2206636628 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — a sliding window
// with a per-bit count (32 bits) so the window OR can be updated
// in both directions; while the OR is >= k, shrink from the left
// and keep the shortest length seen.

function minimumSubarrayLength(nums: number[], k: number): number {
    const cnt = new Array(32).fill(0);
    let cur = 0;
    let ans = Infinity;
    let left = 0;
    const add = (val: number, delta: number): void => {
        while (val !== 0) {
            const low = val & -val;
            const b = 31 - Math.clz32(low);
            cnt[b] += delta;
            if (delta > 0) cur |= low;
            else if (cnt[b] === 0) cur &= ~low;
            val ^= low;
        }
    };
    for (let right = 0; right < nums.length; right++) {
        add(nums[right], 1);
        while (cur >= k && left <= right) {
            ans = Math.min(ans, right - left + 1);
            add(nums[left], -1);
            left++;
        }
    }
    return ans === Infinity ? -1 : ans;
}
