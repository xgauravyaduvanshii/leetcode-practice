// LeetCode 3835. Count Subarrays With Cost Less Than or Equal to K — Medium
// https://leetcode.com/problems/count-subarrays-with-cost-less-than-or-equal-to-k/
// Submission 2208696592 — Accepted, TypeScript (812/812)
//
// My thinking: the cost of a subarray only grows when the window gets
// wider — both the range (max - min) and the length are non-decreasing
// as the right end moves out — so once a window costs more than k,
// every wider window starting at the same left end costs more too.
// That monotonicity is what makes a sliding window work: I grow the
// right end one step at a time and shrink the left end just until the
// window is affordable again. Two monotonic queues track the window's
// max and min in O(1) each (one decreasing, one increasing, both
// holding indices and dropping anything that leaves the window), so
// each element is pushed and popped at most once. With the window
// [left..right] affordable, every subarray ending at right that starts
// at left or later is affordable too, which is (right - left + 1)
// subarrays — I add that count and move on.
function countSubarrays(nums: number[], k: number): number {
    const maxQ: number[] = []; // indices, nums values strictly decreasing
    const minQ: number[] = []; // indices, nums values strictly increasing
    let maxHead = 0; // front of maxQ (avoids O(n) shift)
    let minHead = 0; // front of minQ
    let ans = 0;
    let left = 0;
    for (let right = 0; right < nums.length; right++) {
        const x = nums[right];
        while (maxQ.length > maxHead && nums[maxQ[maxQ.length - 1]] <= x) maxQ.pop();
        maxQ.push(right);
        while (minQ.length > minHead && nums[minQ[minQ.length - 1]] >= x) minQ.pop();
        minQ.push(right);
        while ((nums[maxQ[maxHead]] - nums[minQ[minHead]]) * (right - left + 1) > k) {
            if (maxQ[maxHead] === left) maxHead++;
            if (minQ[minHead] === left) minHead++;
            left++;
        }
        ans += right - left + 1;
    }
    return ans;
}
