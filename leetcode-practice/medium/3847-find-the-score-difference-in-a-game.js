// LeetCode 3847. Find the Score Difference in a Game — Medium
// https://leetcode.com/problems/find-the-score-difference-in-a-game/
// Submission 2208728194 — Accepted, JavaScript (1053/1053)
/**
 * @param {number[]} nums
 * @return {number}
 */
var scoreDifference = function(nums) {
    // My thinking: only one player is active at a time, and the points of
    // a game always go to whoever is active when that game is played. So
    // I walk the games in order keeping a single flag for which player is
    // active. Before a game is played, the players swap whenever the
    // game's points are odd, and they swap again on every 6th game
    // (indices 5, 11, 17, ...); if both rules fire on the same game the
    // two swaps cancel out. Then the active player gains that game's
    // points. The answer is the first player's total minus the second
    // player's total.
    let first = 0;
    let second = 0;
    let activeFirst = true; // the first player starts active
    for (let i = 0; i < nums.length; i++) {
        const x = nums[i];
        if (x % 2 === 1) activeFirst = !activeFirst;
        if (i % 6 === 5) activeFirst = !activeFirst;
        if (activeFirst) first += x;
        else second += x;
    }
    return first - second;
};
