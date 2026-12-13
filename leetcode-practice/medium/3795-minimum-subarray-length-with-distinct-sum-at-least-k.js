// LeetCode 3795. Minimum Subarray Length With Distinct Sum At Least K — Medium
// https://leetcode.com/problems/minimum-subarray-length-with-distinct-sum-at-least-k/
// Submission 2208551935 — Accepted, JavaScript (1031/1031)
//
// My thinking: the distinct sum of a window only grows when a value
// appears for the first time, so I slide a window and keep a count of
// each value. Whenever the distinct sum reaches k, I shrink the window
// from the left as far as possible while it still reaches k, recording
// the shortest length seen. Each value's contribution is added once
// when its count goes 0 -> 1 and removed once when it goes 1 -> 0.
var minLength = function(nums, k) {
    const cnt = new Map();
    let distinct = 0;
    let ans = nums.length + 1;
    let left = 0;
    for (let right = 0; right < nums.length; right++) {
        const x = nums[right];
        const c = cnt.get(x) || 0;
        if (c === 0) distinct += x;
        cnt.set(x, c + 1);
        while (distinct >= k) {
            ans = Math.min(ans, right - left + 1);
            const y = nums[left];
            const cy = cnt.get(y) - 1;
            cnt.set(y, cy);
            if (cy === 0) distinct -= y;
            left++;
        }
    }
    return ans <= nums.length ? ans : -1;
};
