// LeetCode 3766. Minimum Operations to Make Binary Palindrome — Medium
// https://leetcode.com/problems/minimum-operations-to-make-binary-palindrome/
// Submission 2208427052 — Accepted, TypeScript (1029/1029)
//
// My thinking: changing a number by 1 costs 1, so the cheapest
// way to reach a binary palindrome is simply the distance to the
// nearest one. Instead of scanning every number, I build all
// binary palindromes directly by mirroring each possible first
// half, sort them, and for each query binary-search the list and
// take the closer of the two neighbours around it. (An earlier
// attempt that generated palindromes by scanning was too slow,
// so only this mirroring version is filed.)
function minOperations(nums: number[]): number[] {
    const palindromes: number[] = [0];
    for (let len = 1; len <= 14; len++) {
        const halfLen = Math.floor((len + 1) / 2);
        const start = 1 << (halfLen - 1);
        const end = 1 << halfLen;
        for (let half = start; half < end; half++) {
            let p = half;
            let x = len % 2 === 1 ? Math.floor(half / 2) : half;
            while (x > 0) {
                p = p * 2 + (x & 1);
                x = Math.floor(x / 2);
            }
            palindromes.push(p);
        }
    }
    palindromes.sort((a, b) => a - b);
    const answer: number[] = [];
    for (const x of nums) {
        let lo = 0;
        let hi = palindromes.length;
        while (lo < hi) {
            const mid = Math.floor((lo + hi) / 2);
            if (palindromes[mid] < x) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        let best = Math.abs(palindromes[lo] - x);
        if (lo > 0) {
            best = Math.min(best, Math.abs(palindromes[lo - 1] - x));
        }
        answer.push(best);
    }
    return answer;
};
