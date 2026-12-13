// LeetCode 3457. Eat Pizzas! — Medium
// https://leetcode.com/problems/eat-pizzas/
// Submission 2207410936 — Accepted, C++
//
// My thinking: same idea as the Python version — there are n / 4 days:
// the odd-numbered days gain the heaviest pizza of their four, the
// even-numbered days gain the second-heaviest. Sort the pizzas. The
// counted pizzas must come from the top of the sorted order — an odd
// day spends one big pizza (its heaviest, counted) and three small
// ones as filler, while an even day spends two big pizzas (its
// heaviest, wasted, and its second-heaviest, counted) and two small
// ones as filler. So take the largest odd + 2 * even pizzas as the
// "top" group: the largest `odd` of them are the odd-day gains, and
// the remaining 2 * even, paired up from the top, give the even-day
// gains as the smaller member of each pair. The rest are filler and
// never counted.
#include <algorithm>
#include <vector>
using namespace std;

class Solution {
public:
    long long maxWeight(vector<int>& pizzas) {
        sort(pizzas.begin(), pizzas.end());
        int n = (int)pizzas.size();
        int days = n / 4;
        int odd = (days + 1) / 2;
        int even = days / 2;
        // Largest `odd` pizzas: the odd-day gains.
        long long total = 0;
        for (int i = n - odd; i < n; i++) total += pizzas[i];
        // Next 2 * even largest, in ascending order, paired up from
        // the top; the smaller of each pair is an even-day gain.
        for (int i = n - odd - 2 * even; i < n - odd; i += 2) {
            total += pizzas[i];
        }
        return total;
    }
};
