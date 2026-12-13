// LeetCode 3984. Divisible Game — Medium
// https://leetcode.com/problems/divisible-game/
// Submission 2209146949 — Accepted, JavaScript
//
// My thinking: for a fixed divisor k, Alice's and Bob's scores only
// depend on the subsequence of numbers divisible by k, and the
// difference (Alice minus Bob) for that subsequence is a classic
// maximum-subarray problem on the transformed values: I track the
// running prefix sums and the smallest "base" seen so far, which
// gives the best difference for this k in one pass. Every number
// contributes its own divisors, so I enumerate divisors of each
// number by trial division up to its square root and group the
// positions by divisor. A divisor that divides nothing still gives
// a difference of minus the smallest number in the array. I take
// the best difference over all candidate divisors and multiply by
// that divisor, modulo 1e9 + 7.
var divisibleGame = function(nums) {
    const MOD = 1000000007;
    const n = nums.length;
    const pref = new Array(n + 1).fill(0);
    for (let i = 0; i < n; i++) pref[i + 1] = pref[i] + nums[i];
    const divs = new Map();
    const add = (d, i, x) => {
        if (!divs.has(d)) divs.set(d, []);
        divs.get(d).push([i, x]);
    };
    for (let i = 0; i < n; i++) {
        const x = nums[i];
        if (x < 2) continue;
        const r = Math.floor(Math.sqrt(x));
        for (let d = 2; d <= r; d++) {
            if (x % d === 0) {
                add(d, i, x);
                const q = x / d;
                if (q !== d && q > 1) add(q, i, x);
            }
        }
        add(x, i, x);
    }
    const candidates = [...new Set([...divs.keys(), 2])].sort((a, b) => a - b);
    let bestDiff = null;
    let bestK = null;
    const minNum = Math.min(...nums);
    for (const k of candidates) {
        const pos = divs.get(k);
        let diff;
        if (!pos) {
            diff = -minNum;
        } else {
            let best = null;
            let minVal = null;
            let dsum = 0;
            for (const [p, v] of pos) {
                const cur = 2 * (dsum + v) - pref[p + 1];
                const base = 2 * dsum - pref[p];
                if (minVal === null || base < minVal) minVal = base;
                const cand = cur - minVal;
                if (best === null || cand > best) best = cand;
                dsum += v;
            }
            diff = best;
        }
        if (bestDiff === null || diff > bestDiff) {
            bestDiff = diff;
            bestK = k;
        }
    }
    return ((bestDiff * bestK) % MOD + MOD) % MOD;
};
