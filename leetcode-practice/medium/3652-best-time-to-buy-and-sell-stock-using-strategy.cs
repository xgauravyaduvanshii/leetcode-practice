// LeetCode 3652. Best Time to Buy and Sell Stock using Strategy — Medium
// https://leetcode.com/problems/best-time-to-buy-and-sell-stock-using-strategy/
// Submission 2208035531 — Accepted, C# (976/976)
//
// My thinking: same idea as the Python version — the base
// profit is the sum of strategy[i] * prices[i] over all days,
// and the modification is optional, so the answer is at least
// the base profit. For any length-k window, the modification
// sets its first k/2 entries to 0 (hold) and its last k/2
// entries to 1 (sell). With prefix sums of prices and of
// strategy[i] * prices[i], the candidate profit for a window
// is the base profit, minus the window's original
// strategy-weighted sum, plus the sum of prices over the
// window's second half (the part that becomes 1s; the first
// half contributes 0). I evaluate every window in O(1) each
// and take the best candidate against the unmodified base.
// Values are long because n and prices[i] both reach 1e5.
// O(n) time, O(n) extra space for the prefix sums.
public class Solution {
    public long MaxProfit(int[] prices, int[] strategy, int k) {
        int n = prices.Length;
        long[] prefPrice = new long[n + 1];
        long[] prefWeighted = new long[n + 1];
        for (int i = 0; i < n; i++) {
            prefPrice[i + 1] = prefPrice[i] + prices[i];
            prefWeighted[i + 1] = prefWeighted[i] + (long)strategy[i] * prices[i];
        }
        long baseProfit = prefWeighted[n];
        long best = baseProfit;
        int half = k / 2;
        for (int i = 0; i <= n - k; i++) {
            long original = prefWeighted[i + k] - prefWeighted[i];
            long secondHalf = prefPrice[i + k] - prefPrice[i + half];
            best = Math.Max(best, baseProfit - original + secondHalf);
        }
        return best;
    }
}
