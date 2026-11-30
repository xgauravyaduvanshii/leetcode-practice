// LeetCode 2967. Minimum Cost to Make Array Equalindromic — Medium
// https://leetcode.com/problems/minimum-cost-to-make-array-equalindromic/
// Submission 2206239964 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — the cheapest
// palindrome to change every number to must sit near the median,
// because moving the target away from the median only grows the
// total distance. I take the median and build the few palindromes
// around it — same length, one shorter, one longer, plus the all-9s
// and 10...01 edge cases — then keep the nearest palindrome below
// and the nearest above, and return the smaller of their total
// costs. A palindrome is built by mirroring its first half.
var minimumCost = function(nums) {
    nums.sort((a, b) => a - b);
    const m = nums[Math.floor(nums.length / 2)];
    const build = (prefix, odd) => {
        const s = String(prefix);
        const rev = s.split('').reverse().join('');
        return Number(odd ? s + rev.slice(1) : s + rev);
    };
    const s = String(m);
    const length = s.length;
    const cands = new Set();
    for (const ln of [length - 1, length, length + 1]) {
        if (ln <= 0) continue;
        const half = Math.floor((ln + 1) / 2);
        const base = ln === length ? Number(s.slice(0, half)) : 10 ** (half - 1);
        for (const p of [base - 1, base, base + 1]) {
            if (p > 0) cands.add(build(p, ln % 2 === 1));
        }
    }
    if (length > 1) cands.add(10 ** (length - 1) - 1);
    cands.add(10 ** length + 1);
    const below = [...cands].filter(c => c <= m);
    const above = [...cands].filter(c => c >= m);
    const picks = [];
    if (below.length) picks.push(Math.max(...below));
    if (above.length) picks.push(Math.min(...above));
    let best = Infinity;
    for (const p of picks) {
        let cost = 0;
        for (const x of nums) cost += Math.abs(x - p);
        best = Math.min(best, cost);
    }
    return best;
};
