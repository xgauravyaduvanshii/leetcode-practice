// LeetCode 3186. Maximum Total Damage With Spell Casting — Medium
// https://leetcode.com/problems/maximum-total-damage-with-spell-casting/
// Submission 2206757977 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — group equal
// powers, sort them, and DP over them: taking power v adds
// v * count and combines with the best over powers below v - 2,
// so every taken pair stays more than 2 apart.

function maximumTotalDamage(power: number[]): number {
    const counts = new Map<number, number>();
    for (const p of power) {
        counts.set(p, (counts.get(p) ?? 0) + 1);
    }
    const vals = [...counts.keys()].sort((a, b) => a - b);
    const dp: number[] = new Array(vals.length + 1).fill(0);
    let j = 0;
    for (let i = 0; i < vals.length; i++) {
        const v = vals[i];
        while (vals[j] < v - 2) {
            j++;
        }
        dp[i + 1] = Math.max(dp[i], dp[j] + v * (counts.get(v) ?? 0));
    }
    return dp[vals.length];
};
