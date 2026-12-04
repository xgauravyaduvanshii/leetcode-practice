// LeetCode 4032. Longest Subarray With at Most K Distinct Prime Factors — Medium
// https://leetcode.com/problems/longest-subarray-with-at-most-k-distinct-prime-factors/
// Submission 2209303340 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — a subarray is
// valid when the union of its elements' distinct prime factors
// has at most k members, and validity is monotone in the window,
// so a sliding window applies. A smallest-prime-factor sieve up
// to max(nums) factors each element fast, and a Map counts the
// distinct primes in the current window as it expands and shrinks.
var longestSubarray = function(nums, k) {
    let maxV = 0;
    for (const v of nums) if (v > maxV) maxV = v;
    const spf = new Array(maxV + 1);
    for (let i = 0; i <= maxV; i++) spf[i] = i;
    for (let i = 2; i * i <= maxV; i++) {
        if (spf[i] === i) {
            for (let j = i * i; j <= maxV; j += i) {
                if (spf[j] === j) spf[j] = i;
            }
        }
    }
    const factors = (x) => {
        const res = [];
        while (x > 1) {
            const p = spf[x];
            res.push(p);
            while (x % p === 0) x /= p;
        }
        return res;
    };
    const cnt = new Map();
    let distinct = 0, ans = 0, left = 0;
    for (let right = 0; right < nums.length; right++) {
        for (const p of factors(nums[right])) {
            const c = cnt.get(p) || 0;
            if (c === 0) distinct++;
            cnt.set(p, c + 1);
        }
        while (distinct > k) {
            for (const p of factors(nums[left])) {
                cnt.set(p, cnt.get(p) - 1);
                if (cnt.get(p) === 0) distinct--;
            }
            left++;
        }
        ans = Math.max(ans, right - left + 1);
    }
    return ans;
};
