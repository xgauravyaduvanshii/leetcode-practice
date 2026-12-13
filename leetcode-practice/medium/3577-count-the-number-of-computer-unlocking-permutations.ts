// LeetCode 3577. Count the Number of Computer Unlocking Permutations — Medium
// https://leetcode.com/problems/count-the-number-of-computer-unlocking-permutations/
// Submission 2207833833 — Accepted, TypeScript (833/833)
//
// My thinking: same idea as the Python version — every computer
// except 0 is unlocked through a chain starting at computer 0, and
// each step needs a strictly lower complexity than the computer it
// unlocks, so every unlocked computer has a higher complexity than
// computer 0. If any computer has complexity <= complexity[0] it
// can never be unlocked and the answer is 0. Otherwise computer 0
// alone can unlock any of the rest, so every ordering of the other
// n-1 computers works: (n-1)! mod 1e9+7. Products stay below
// 1e9 * 1e5, so plain JS numbers are exact here.
function countPermutations(complexity: number[]): number {
    const MOD = 1_000_000_007;
    const root = complexity[0];
    for (let i = 1; i < complexity.length; i++) {
        if (complexity[i] <= root) return 0;
    }
    let ans = 1;
    for (let i = 2; i < complexity.length; i++) {
        ans = (ans * i) % MOD;
    }
    return ans;
}
