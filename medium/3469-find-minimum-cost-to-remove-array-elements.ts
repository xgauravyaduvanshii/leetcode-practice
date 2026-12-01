// LeetCode 3469. Find Minimum Cost to Remove Array Elements — Medium
// https://leetcode.com/problems/find-minimum-cost-to-remove-array-elements/
// Submission 2207444113 — Accepted, TypeScript
//
// My thinking: each operation removes two of the first three elements
// and charges the larger of the two, so the whole game is decided by
// which pairs I pick from the front. After removing two of the first
// three, exactly one of them is left over, and it becomes the new
// first element — so at any moment there is at most one "held" element
// sitting in front of the remaining suffix. I keep two tables, filled
// from the back: A[i] is the cheapest cost to remove nums[i:] with
// nothing held, and C[i][j] is the cheapest cost to remove the held
// nums[j] followed by nums[i:]. From A[i] I try the three pairs of the
// first three elements: pairing i with i+1 leaves nums[i+2:]; pairing
// i with i+2 leaves nums[i+1] held in front of nums[i+3:]; pairing
// i+1 with i+2 leaves nums[i] held in front of nums[i+3:]. From
// C[i][j] I try the three pairs of [held, nums[i], nums[i+1]] the same
// way. With fewer than three elements left, one operation clears them
// all for the maximum. The answer is A[0]; the tables are O(n^2)
// states with O(1) work each.

function minCost(nums: number[]): number {
    const n = nums.length;
    // A[i]: min cost to remove nums[i:] with nothing held.
    const A = new Array<number>(n + 2).fill(0);
    // C[i][j]: min cost to remove [nums[j]] + nums[i:] (j < i).
    const C: number[][] = Array.from({ length: n + 2 }, () => new Array<number>(n).fill(0));
    // Only the held element remains: remove it alone.
    for (let j = 0; j < n; j++) {
        C[n][j] = nums[j];
    }

    for (let i = n - 1; i >= 0; i--) {
        if (i === n - 1) {
            A[i] = nums[i];
        } else if (i === n - 2) {
            A[i] = Math.max(nums[i], nums[i + 1]);
        } else {
            A[i] = Math.min(
                // Pair nums[i] with nums[i+1]; nums[i+2:] remains.
                Math.max(nums[i], nums[i + 1]) + A[i + 2],
                // Pair nums[i] with nums[i+2]; nums[i+1] stays held.
                Math.max(nums[i], nums[i + 2]) + C[i + 3][i + 1],
                // Pair nums[i+1] with nums[i+2]; nums[i] stays held.
                Math.max(nums[i + 1], nums[i + 2]) + C[i + 3][i],
            );
        }
        // Fill C[i][j] for every earlier held element.
        if (i === n - 1) {
            for (let j = 0; j < i; j++) {
                C[i][j] = Math.max(nums[j], nums[i]);
            }
        } else if (i <= n - 2) {
            for (let j = 0; j < i; j++) {
                C[i][j] = Math.min(
                    // Pair the held element with nums[i].
                    Math.max(nums[j], nums[i]) + A[i + 1],
                    // Pair the held element with nums[i+1]; nums[i]
                    // stays held in front of nums[i+2:].
                    Math.max(nums[j], nums[i + 1]) + C[i + 2][i],
                    // Pair nums[i] with nums[i+1]; the held element
                    // stays held in front of nums[i+2:].
                    Math.max(nums[i], nums[i + 1]) + C[i + 2][j],
                );
            }
        }
    }
    return A[0];
}
