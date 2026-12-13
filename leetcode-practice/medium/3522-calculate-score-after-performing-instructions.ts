// LeetCode 3522. Calculate Score After Performing Instructions — Medium
// https://leetcode.com/problems/calculate-score-after-performing-instructions/
// Submission 2207562425 — Accepted, TypeScript (646/646)
//
// My thinking: same idea as the Python version — just simulate the
// process exactly as described. Keep a visited flag per index and a
// program counter starting at 0: an "add" adds values[i] to the score
// and moves to i + 1, a "jump" moves to i + values[i] without changing
// the score. Stop as soon as the counter leaves the array or lands on
// an index already visited (that instruction is not executed again).
// The score at that point is the answer.
function calculateScore(instructions: string[], values: number[]): number {
    const n = instructions.length;
    const visited = new Array<boolean>(n).fill(false);
    let i = 0;
    let score = 0;
    while (i >= 0 && i < n && !visited[i]) {
        visited[i] = true;
        if (instructions[i] === "add") {
            score += values[i];
            i++;
        } else {
            i += values[i];
        }
    }
    return score;
}
