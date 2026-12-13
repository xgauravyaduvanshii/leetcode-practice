// LeetCode 121. Best Time to Buy and Sell Stock — Easy
// https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
// Submission 2213295036 — Accepted, TypeScript

// My thinking: Track the lowest price seen so far; every day, the best
// profit is the current price minus that low.
function maxProfit(prices: number[]): number {
    let minPrice = prices[0];
    let best = 0;
    for (const price of prices) {
        if (price < minPrice) {
            minPrice = price;
        } else if (price - minPrice > best) {
            best = price - minPrice;
        }
    }
    return best;
}
