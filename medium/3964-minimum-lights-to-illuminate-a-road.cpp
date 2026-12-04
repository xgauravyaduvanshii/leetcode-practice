// LeetCode 3964. Minimum Lights to Illuminate a Road — Medium
// https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
// Submission 2208990976 — Accepted, C++ (999/999 testcases)
//
// My thinking: same idea as the Python version — a difference
// array marks every position already lit by a working bulb, so
// one prefix pass tells me which positions are still dark. I then
// walk left to right; at the first dark position i I install a
// bulb as far right as I can while still covering i, which is
// position i + 1 (it lights i - 1 through i + 2), and I skip past
// everything that bulb lights. Placing each bulb as far right as
// possible never hurts, because any bulb covering i reaches no
// further right, so this greedy walk uses the fewest bulbs.
//
// Filing note: the verbatim code handoff was not in my context, so
// this file was recovered from the browser run's screenshots (lines
// 1-8 and 18-33 visible). Lines 9-17 were never visible in any
// screenshot; they are reconstructed from the Python twin and the
// visible tail — and the result is verified against brute force
// locally.
#include <algorithm>
#include <vector>

using namespace std;

class Solution {
public:
    int minLights(vector<int>& lights) {
        int n = lights.size();
        vector<int> diff(n + 1, 0);
        for (int i = 0; i < n; i++) {
            int v = lights[i];
            if (v) {
                diff[max(0, i - v)]++;
                if (i + v + 1 < n) diff[i + v + 1]--;
            }
        }
        vector<int> visible(n, 0);
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            visible[i] = cur > 0;
        }
        int ans = 0;
        int i = 0;
        while (i < n) {
            if (visible[i]) {
                i++;
            } else {
                ans++;
                int j = min(i + 1, n - 1);
                for (int k = max(0, j - 1); k < min(n, j + 2); k++) visible[k] = 1;
                i = j + 2;
            }
        }
        return ans;
    }
};
