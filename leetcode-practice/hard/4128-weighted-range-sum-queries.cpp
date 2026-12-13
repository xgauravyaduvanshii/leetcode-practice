// LeetCode 4128. Weighted Range Sum Queries — Hard
// https://leetcode.com/problems/weighted-range-sum-queries/
// Submission 2209671398 — Accepted, C++ (981/981 testcases)
//
// My thinking: same idea as the Python version — the weighted sum
// over [l, r] is the sum of (j+1)*nums[j] over the range minus l
// times the plain sum of nums[j] over the range. Two Fenwick trees,
// one for the values and one for (index+1)*value, answer each range
// sum and point update in log time.
#include <algorithm>
#include <vector>

using namespace std;

class Solution {
public:
    vector<long long> rangeWeightedSum(vector<int>& nums, vector<vector<int>>& queries) {
        int n = nums.size();
        vector<long long> bit1(n + 1, 0), bit2(n + 1, 0);

        auto add = [&](vector<long long>& bit, int i, long long delta) {
            for (++i; i <= n; i += i & -i) {
                bit[i] += delta;
            }
        };

        auto prefix = [&](vector<long long>& bit, int i) {
            long long total = 0;
            for (++i; i > 0; i -= i & -i) {
                total += bit[i];
            }
            return total;
        };

        auto rangeSum = [&](vector<long long>& bit, int left, int right) {
            long long result = prefix(bit, right);
            if (left > 0) {
                result -= prefix(bit, left - 1);
            }
            return result;
        };

        for (int j = 0; j < n; ++j) {
            add(bit1, j, nums[j]);
            add(bit2, j, 1LL * (j + 1) * nums[j]);
        }

        vector<long long> answer;
        for (auto& query : queries) {
            if (query[0] == 1) {
                int idx = query[1];
                long long delta = (long long)query[2] - nums[idx];
                nums[idx] = query[2];
                add(bit1, idx, delta);
                add(bit2, idx, (idx + 1) * delta);
            } else {
                int left = query[1], right = query[2];
                answer.push_back(rangeSum(bit2, left, right) - 1LL * left * rangeSum(bit1, left, right));
            }
        }
        return answer;
    }
};
