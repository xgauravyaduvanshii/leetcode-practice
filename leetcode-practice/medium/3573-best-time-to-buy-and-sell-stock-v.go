// LeetCode 3573. Best Time to Buy and Sell Stock V — Medium
// https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v/
// Submission 2207828508 — Accepted, Go (777/777)
//
// My thinking: same idea as the Python version — dp[t][i] is the
// best profit using at most t transactions over the first i+1 days.
// A transaction closing on day i is a normal sale (buy on day j:
// prices[i] - prices[j]) or a short buy-back (sell on day j:
// prices[j] - prices[i]), stacked on the best profit with one
// fewer transaction through day j-1. Two running maxima track the
// best buy and short entries, so each transaction layer costs one
// linear pass. Profits use int64 because k moves of up to 1e9 each
// overflow a 32-bit int; the judge's signature returns int64.
func maximumProfit(prices []int, k int) int64 {
	n := len(prices)
	prev := make([]int64, n)
	for t := 0; t < k; t++ {
		curr := make([]int64, n)
		// j = 0 entries: dp[t-1][-1] is 0 (no days used yet).
		bestBuy := int64(-prices[0])
		bestShort := int64(prices[0])
		for i := 1; i < n; i++ {
			p := int64(prices[i])
			curr[i] = curr[i-1]
			if v := p + bestBuy; v > curr[i] {
				curr[i] = v
			}
			if v := -p + bestShort; v > curr[i] {
				curr[i] = v
			}
			if v := prev[i-1] - p; v > bestBuy {
				bestBuy = v
			}
			if v := prev[i-1] + p; v > bestShort {
				bestShort = v
			}
		}
		prev = curr
	}
	return prev[n-1]
}
