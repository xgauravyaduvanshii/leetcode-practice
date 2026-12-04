// LeetCode 4008. Minimum Initial Strength to Defeat All Monsters — Medium
// https://leetcode.com/problems/minimum-initial-strength-to-defeat-all-monsters/
// Submission 2209248672 — Accepted, C++
//
// My thinking: same idea as the Python version — strength only
// ever decreases by the monsters already fought, and a bonus only
// helps decide the current fight, never adding strength. So at
// monster i my remaining strength is the initial strength minus
// the sum of all earlier monsters, and I need initial - prefix +
// bonus >= monster. That forces initial to be at least prefix +
// monster - bonus whenever the bonus alone falls short; the answer
// is the largest such demand over all monsters. A difference array
// gives every monster's bonus in one left-to-right pass.
class Solution {
public:
    long long minInitialStrength(vector<int>& monsters, vector<vector<int>>& boosts) {
        int n = monsters.size();
        vector<long long> diff(n + 1, 0);
        for (auto& b : boosts) {
            int l = b[0], r = b[1];
            long long v = b[2];
            diff[l] += v;
            if (r + 1 < n) diff[r + 1] -= v;
        }
        long long answer = 0;
        long long prefix = 0;
        long long bonus = 0;
        for (int i = 0; i < n; i++) {
            bonus += diff[i];
            if (bonus < monsters[i]) {
                answer = max(answer, prefix + monsters[i] - bonus);
            }
            prefix += monsters[i];
        }
        return answer;
    }
};
