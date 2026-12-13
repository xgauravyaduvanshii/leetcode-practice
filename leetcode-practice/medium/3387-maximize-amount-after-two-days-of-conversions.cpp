// LeetCode 3387. Maximize Amount After Two Days of Conversions — Medium
// https://leetcode.com/problems/maximize-amount-after-two-days-of-conversions/
// Submission 2207278550 — Accepted, C++
//
// My thinking: the two days are independent except for the currency I hold
// overnight. On each day the rates never contradict each other, so the best
// amount of any currency I can hold is just the best path through that day's
// conversion graph — I relax every edge until nothing improves
// (Bellman-Ford style, with the reverse edge at 1 / rate). On day 1 I start
// with 1.0 of the initial currency and record the best amount of every
// currency. On day 2 the best rate back to the initial currency from some
// currency c is 1 over the best day-2 amount of c, so the best final amount
// through c is day1[c] / day2[c]. I take the best over all currencies,
// including just holding the initial currency itself (which gives 1.0).

class Solution {
public:
    double maxAmount(string initialCurrency, vector<vector<string>>& pairs1, vector<double>& rates1, vector<vector<string>>& pairs2, vector<double>& rates2) {
        auto bestFromStart = [&](vector<vector<string>>& pairs, vector<double>& rates) {
            unordered_map<string, vector<pair<string, double>>> adj;
            for (size_t i = 0; i < pairs.size(); i++) {
                string a = pairs[i][0], b = pairs[i][1];
                double r = rates[i];
                adj[a].push_back({b, r});
                adj[b].push_back({a, 1.0 / r});
            }
            unordered_map<string, double> best;
            best[initialCurrency] = 1.0;
            // No arbitrage cycle exists (rates are consistent), so relaxing
            // until nothing changes settles every currency.
            for (size_t round = 0; round < adj.size(); round++) {
                bool changed = false;
                for (auto& [a, edges] : adj) {
                    auto it = best.find(a);
                    if (it == best.end()) continue;
                    for (auto& [b, r] : edges) {
                        double value = it->second * r;
                        auto jt = best.find(b);
                        if (jt == best.end() || value > jt->second) {
                            best[b] = value;
                            changed = true;
                        }
                    }
                }
                if (!changed) break;
            }
            return best;
        };

        auto day1 = bestFromStart(pairs1, rates1);
        auto day2 = bestFromStart(pairs2, rates2);
        double answer = 1.0;
        for (auto& [currency, amount] : day1) {
            auto it = day2.find(currency);
            if (it != day2.end() && it->second > 0) {
                answer = max(answer, amount / it->second);
            }
        }
        return answer;
    }
};
