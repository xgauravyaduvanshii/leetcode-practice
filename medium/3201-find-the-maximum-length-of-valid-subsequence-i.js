// LeetCode 3201. Find the Maximum Length of Valid Subsequence I — Medium
// https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-i/
// Submission 2206764496 — Accepted, JavaScript
//
// My thinking: same idea as the Python version — best of the
// all-even count, the all-odd count, and the two greedy
// alternating-parity runs (starting even / starting odd).

var maximumLength = function(nums) {
    let cnt = [0, 0];
    for (const x of nums) cnt[x & 1]++;
    let ans = Math.max(cnt[0], cnt[1]);
    for (let start = 0; start < 2; start++) {
        let expect = start, cur = 0;
        for (const x of nums) {
            if ((x & 1) === expect) {
                cur++;
                expect ^= 1;
            }
        }
        ans = Math.max(ans, cur);
    }
    return ans;
};
