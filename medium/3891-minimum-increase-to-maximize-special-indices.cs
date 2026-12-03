// LeetCode 3891. Minimum Increase to Maximize Special Indices — Medium
// https://leetcode.com/problems/minimum-increase-to-maximize-special-indices/
// Submission 2208876530 — Accepted, C# (1027/1027 testcases)
//
// My thinking: an index can only be special if it ends up strictly
// above both of its neighbours, and I can only raise numbers, never
// lower them. So making index i special costs exactly
// max(0, max(nums[i-1], nums[i+1]) + 1 - nums[i]) — raising a neighbour
// can never make this cheaper, and raising i itself never helps any
// other index, because special indices cannot sit next to each other
// and i's only neighbours are i-1 and i+1. That turns the whole problem
// into picking a set of non-adjacent indices: I walk the candidate
// indices from left to right keeping the best result so far, and at
// each index I compare skipping it with taking it (which adds one
// special index and its cost on top of the best result up to two
// places back). When two choices give the same count of special
// indices I keep the cheaper one, so the walk ends with the maximum
// count at the minimum total cost. Longs are used because the total
// cost can exceed 32 bits.
public class Solution {
    public long MinIncrease(int[] nums) {
        // Best up to the previous index, and up to the one before it:
        // each is a (special count, total cost) pair.
        long prevCount = 0, prevCost = 0;
        long bestCount = 0, bestCost = 0;
        for (int i = 1; i < nums.Length - 1; i++) {
            long cost = Math.Max(0L, (long)Math.Max(nums[i - 1], nums[i + 1]) + 1 - nums[i]);
            long takeCount = prevCount + 1;
            long takeCost = prevCost + cost;
            long newCount, newCost;
            if (takeCount > bestCount || (takeCount == bestCount && takeCost < bestCost)) {
                newCount = takeCount;
                newCost = takeCost;
            } else {
                newCount = bestCount;
                newCost = bestCost;
            }
            prevCount = bestCount;
            prevCost = bestCost;
            bestCount = newCount;
            bestCost = newCost;
        }
        return bestCost;
    }
}
