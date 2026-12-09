// LeetCode 228. Summary Ranges — Easy
// https://leetcode.com/problems/summary-ranges/
// Submission 2213340256 — Accepted, TypeScript

// My thinking: Scan the sorted numbers, extending each run while the next
// value continues the sequence, then record the run as a single number or
// a start-to-end range.
function summaryRanges(nums: number[]): string[] {
    const result: string[] = [];
    let i = 0;
    while (i < nums.length) {
        const start = nums[i];
        while (i + 1 < nums.length && nums[i + 1] === nums[i] + 1) {
            i++;
        }
        const end = nums[i];
        result.push(start === end ? `${start}` : `${start}->${end}`);
        i++;
    }
    return result;
}
