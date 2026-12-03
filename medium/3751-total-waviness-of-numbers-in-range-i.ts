// LeetCode 3751. Total Waviness of Numbers in Range I — Medium
// https://leetcode.com/problems/total-waviness-of-numbers-in-range-i/
// Submission 2208398098 — Accepted, TypeScript (1029/1029)
//
// My thinking: a number's waviness is just the count of its
// middle digits that are strictly higher than both neighbours
// (a peak) or strictly lower than both (a valley), so I walk
// every number in the range, look at each interior digit
// against its two neighbours, and add one for each peak or
// valley I find.
function totalWaviness(num1: number, num2: number): number {
    let total = 0;
    for (let n = num1; n <= num2; n++) {
        const s = String(n);
        for (let i = 1; i < s.length - 1; i++) {
            if ((s[i] > s[i - 1] && s[i] > s[i + 1]) || (s[i] < s[i - 1] && s[i] < s[i + 1])) {
                total++;
            }
        }
    }
    return total;
};
