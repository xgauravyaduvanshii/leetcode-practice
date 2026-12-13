// LeetCode 1. Two Sum — Easy
// https://leetcode.com/problems/two-sum/
// Submission 2213237457 — Accepted, TypeScript

// My thinking: I remember each number I have seen and where it was, so
// for each new number I can check in one step whether its complement
// (target minus the number) was seen before, which gives the pair at once.
function twoSum(nums: number[], target: number): number[] {
    const seen = new Map<number, number>();
    for (let i = 0; i < nums.length; i++) {
        const need = target - nums[i];
        if (seen.has(need)) return [seen.get(need)!, i];
        seen.set(nums[i], i);
    }
    return [];
}
