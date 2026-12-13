// LeetCode 3828. Final Element After Subarray Deletions — Medium
// https://leetcode.com/problems/final-element-after-subarray-deletions/
// Submission 2208587491 — Accepted, JavaScript (1015/1015)
//
// My thinking: in each turn the player deletes a proper subarray,
// so any element except the two ends can eventually be removed by
// whoever wants it gone — but the first and last elements are
// special: deleting a subarray that touches an end is the only way
// to remove an end element, and the player who moves first gets to
// protect one end. Working through the game, Alice (maximiser)
// moving first can always force the larger of the two ends to
// survive, and Bob cannot do better than the smaller end, so the
// optimal result is simply max(nums[0], nums[-1]).
/**
 * @param {number[]} nums
 * @return {number}
 */
var finalElement = function(nums) {
    return Math.max(nums[0], nums[nums.length - 1]);
};
