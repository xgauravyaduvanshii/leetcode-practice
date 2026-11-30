// LeetCode 3144. Minimum Substring Partition of Equal Character Frequency — Medium
// https://leetcode.com/problems/minimum-substring-partition-of-equal-character-frequency/
// Submission 2206732738 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — a substring is
// balanced when length == max frequency * distinct letters, so
// DP over split positions, extending each reachable start while
// tracking frequencies and taking a transition on every balanced
// substring.

function minimumSubstringsInPartition(s: string): number {
    const n = s.length;
    const INF = 1e9;
    const dp: number[] = new Array(n + 1).fill(INF);
    dp[0] = 0;
    for (let j = 0; j < n; j++) {
        if (dp[j] === INF) continue;
        const freq: number[] = new Array(26).fill(0);
        let distinct = 0;
        let maxf = 0;
        for (let i = j; i < n; i++) {
            const c = s.charCodeAt(i) - 97;
            if (freq[c] === 0) distinct++;
            freq[c]++;
            if (freq[c] > maxf) maxf = freq[c];
            if (maxf * distinct === i - j + 1) {
                dp[i + 1] = Math.min(dp[i + 1], dp[j] + 1);
            }
        }
    }
    return dp[n];
};
