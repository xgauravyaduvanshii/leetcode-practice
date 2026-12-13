// LeetCode 4053. Minimum Operations to Make Every Element Palindromic — Medium
// https://leetcode.com/problems/minimum-operations-to-make-every-element-palindromic/
// Submission 2209354088 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — each operation adds
// or subtracts 2, so an element's parity never changes and it can
// only become a palindrome of the same parity, and the elements are
// independent, so for each x I just need its distance to the nearest
// same-parity positive palindrome, divided by 2. Walking from x by
// steps of 2 would be too slow, so I precompute every palindrome
// once: mirroring each half from 1 to 99999 gives both the
// even-length and odd-length palindromes, split into even and odd
// lists. Then a binary search finds the nearest same-parity
// palindrome on either side of each x.
let _evenPals = null;
let _oddPals = null;

function _getPals() {
    if (_evenPals) return;
    const pals = new Set();
    for (let half = 1; half < 100000; half++) {
        const s = String(half);
        pals.add(Number(s + [...s].reverse().join('')));
        pals.add(Number(s + [...s.slice(0, -1)].reverse().join('')));
    }
    const sorted = [...pals].sort((a, b) => a - b);
    _evenPals = sorted.filter(p => p % 2 === 0);
    _oddPals = sorted.filter(p => p % 2 === 1);
}

/**
 * @param {number[]} nums
 * @return {number}
 */
var minOperations = function(nums) {
    _getPals();
    let ans = 0;
    for (const x of nums) {
        const lst = x % 2 === 0 ? _evenPals : _oddPals;
        let lo = 0, hi = lst.length;
        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (lst[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        let best = Infinity;
        if (lo < lst.length) best = Math.min(best, Math.abs(x - lst[lo]));
        if (lo > 0) best = Math.min(best, Math.abs(x - lst[lo - 1]));
        ans += best / 2;
    }
    return ans;
};
