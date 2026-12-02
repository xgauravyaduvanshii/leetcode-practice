// LeetCode 3660. Jump Game IX — Medium
// https://leetcode.com/problems/jump-game-ix/
// Submission 2208051202 — Accepted, JavaScript (1002/1002)
//
// My thinking: same idea as the Python version — a cut between
// i and i + 1 is uncrossable exactly when the prefix max up to
// i is at most the suffix min from i + 1, because a forward
// jump needs a smaller value on the right and a backward jump
// needs a larger value on the left, and neither exists across
// such a cut. The array splits into independent segments at
// those cuts, every index in a segment can reach the segment's
// maximum, and that maximum is the prefix max at the segment's
// right end. O(n) time, O(n) extra space.
var maxValue = function(nums) {
    const n = nums.length;
    const prefixMax = new Array(n);
    let running = nums[0];
    for (let i = 0; i < n; i++) {
        running = Math.max(running, nums[i]);
        prefixMax[i] = running;
    }
    const suffixMin = new Array(n);
    running = nums[n - 1];
    for (let i = n - 1; i >= 0; i--) {
        running = Math.min(running, nums[i]);
        suffixMin[i] = running;
    }
    const ans = new Array(n);
    let start = 0;
    for (let i = 0; i < n - 1; i++) {
        if (prefixMax[i] <= suffixMin[i + 1]) {
            for (let j = start; j <= i; j++) ans[j] = prefixMax[i];
            start = i + 1;
        }
    }
    for (let j = start; j < n; j++) ans[j] = prefixMax[n - 1];
    return ans;
};
