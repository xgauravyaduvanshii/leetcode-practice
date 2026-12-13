// LeetCode 3919. Minimum Cost to Move Between Indices — Medium
// https://leetcode.com/problems/minimum-cost-to-move-between-indices/
// Submission 2208900949 — Accepted, C++ (1009/1009 testcases)
//
// My thinking: same idea as the Python version — a direct jump from
// x to y costs the value gap between them, which is exactly the sum
// of the gaps it crosses, so walking through the indices in between
// is never worse than jumping, and the only saving comes from a
// cost-1 move to an index's closest neighbour. Crossing one gap
// therefore has a fixed price in each direction: going right it
// costs 1 when the left index's closest neighbour is the right one,
// otherwise the gap itself; going left it costs 1 when the right
// index's closest neighbour is the left one, otherwise the gap
// itself. I build one prefix sum of the rightward gap prices and
// one of the leftward gap prices, and each query is the difference
// of two prefix sums in the direction of travel, which is O(1)
// after an O(n) setup. Prefix sums use 64-bit integers because the
// values span up to 2e9.
#include <vector>

using namespace std;

class Solution {
public:
    vector<int> minCost(vector<int>& nums, vector<vector<int>>& queries) {
        int n = (int)nums.size();
        vector<int> closest(n);
        closest[0] = 1;
        closest[n - 1] = n - 2;
        for (int i = 1; i < n - 1; i++) {
            long long left = (long long)nums[i] - nums[i - 1];
            long long right = (long long)nums[i + 1] - nums[i];
            closest[i] = (left <= right) ? i - 1 : i + 1;
        }
        vector<long long> rightPref(n, 0), leftPref(n, 0);
        for (int i = 0; i < n - 1; i++) {
            long long cost = (closest[i] == i + 1)
                ? 1
                : (long long)nums[i + 1] - nums[i];
            rightPref[i + 1] = rightPref[i] + cost;
        }
        for (int i = 1; i < n; i++) {
            long long cost = (closest[i] == i - 1)
                ? 1
                : (long long)nums[i] - nums[i - 1];
            leftPref[i] = leftPref[i - 1] + cost;
        }
        vector<int> ans;
        ans.reserve(queries.size());
        for (auto& q : queries) {
            int l = q[0], r = q[1];
            if (l < r) ans.push_back((int)(rightPref[r] - rightPref[l]));
            else if (l > r) ans.push_back((int)(leftPref[l] - leftPref[r]));
            else ans.push_back(0);
        }
        return ans;
    }
};
