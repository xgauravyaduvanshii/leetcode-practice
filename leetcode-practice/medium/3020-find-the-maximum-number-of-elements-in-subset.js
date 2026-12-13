// LeetCode 3020. Find the Maximum Number of Elements in Subset — Medium
// https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset/
// Submission 2206367942 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — climb the squaring
// chain from each starting value, taking two copies per level while
// the next level exists and one copy for the peak; ones are special
// because 1 squared is 1, so an odd count of them forms a mountain
// on its own.
var maximumLength = function(nums) {
    const cnt = new Map();
    for (const v of nums) cnt.set(v, (cnt.get(v) || 0) + 1);
    let ans = 1;
    const ones = cnt.get(1) || 0;
    if (ones > 0) ans = Math.max(ans, ones % 2 === 1 ? ones : ones - 1);
    for (const x of cnt.keys()) {
        if (x === 1) continue;
        let cur = x, length = 0;
        for (;;) {
            if ((cnt.get(cur) || 0) >= 2 && cur * cur <= 1e9 && (cnt.get(cur * cur) || 0) >= 1) {
                length += 2;
                cur *= cur;
            } else if ((cnt.get(cur) || 0) >= 1) {
                length += 1;
                break;
            } else {
                break;
            }
        }
        ans = Math.max(ans, length);
    }
    return ans;
};
