// LeetCode 292. Nim Game — Easy
// https://leetcode.com/problems/nim-game/
// Submission 2213370179 — Accepted, TypeScript

// My thinking: With optimal play the first player loses exactly when the
// heap is a multiple of 4, because the opponent can always complete each
// round to 4 stones.
function canWinNim(n: number): boolean {
    return n % 4 !== 0;
}
