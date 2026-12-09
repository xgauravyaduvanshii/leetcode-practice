// LeetCode 453. Minimum Moves to Equal Array Elements — Easy
// https://leetcode.com/problems/minimum-moves-to-equal-array-elements/
// Submission 2213422375 — Accepted, TypeScript

// My thinking: Incrementing all but one element equals decrementing one
// element, so the cheapest target is the minimum value and the moves are
// the total distance of every element down to it.
function minMoves(nums: number[]): number {
    const min = Math.min(...nums);
    let moves = 0;
    for (const n of nums) {
        moves += n - min;
    }
    return moves;
}
