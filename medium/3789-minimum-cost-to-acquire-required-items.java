// LeetCode 3789. Minimum Cost to Acquire Required Items — Medium
// https://leetcode.com/problems/minimum-cost-to-acquire-required-items/
// Submission 2208542896 — Accepted, Java (1002/1002)
//
// My thinking: a type-3 item serves both requirements at once, so
// the only decision is how many shared items to buy. Buying
// min(need1, need2) shared items covers the overlap, and the rest of
// each requirement is filled by the cheaper of its own item or a
// shared one. Because shared items never hurt (each one also counts
// toward both), taking the full overlap is optimal: each shared item
// costs at most the price of the two separate items it replaces, and
// the leftover single items each cost the cheaper of their own price
// or a shared item.
class Solution {
    public long minimumCost(int cost1, int cost2, int costBoth, int need1, int need2) {
        long shared = Math.min(need1, need2);
        long rem1 = need1 - shared;
        long rem2 = need2 - shared;
        return shared * Math.min(costBoth, (long) cost1 + cost2)
                + rem1 * Math.min(cost1, costBoth)
                + rem2 * Math.min(cost2, costBoth);
    }
}
