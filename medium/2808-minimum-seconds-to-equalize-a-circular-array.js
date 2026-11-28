// LeetCode 2808. Minimum Seconds to Equalize a Circular Array — Medium
// https://leetcode.com/problems/minimum-seconds-to-equalize-a-circular-array/
// Submission 2205305586 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — for each
// distinct value, the time it needs is half its widest gap
// between consecutive occurrences around the circle; take
// the smallest time over all values.
/**
 * @param {number[]} nums
 * @return {number}
 */
var minimumSeconds = function(nums) {
    const n = nums.length;
    const pos = new Map();
    nums.forEach((v, i) => {
        if (!pos.has(v)) pos.set(v, []);
        pos.get(v).push(i);
    });
    let ans = n;
    for (const idxs of pos.values()) {
        let worst = 0;
        for (let k = 0; k < idxs.length; k++) {
            const a = idxs[k];
            const b = k + 1 < idxs.length ? idxs[k + 1] : idxs[0] + n;
            worst = Math.max(worst, b - a);
        }
        ans = Math.min(ans, Math.floor(worst / 2));
    }
    return ans;
};
