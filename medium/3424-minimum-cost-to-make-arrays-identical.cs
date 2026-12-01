// LeetCode 3424. Minimum Cost to Make Arrays Identical — Medium
// https://leetcode.com/problems/minimum-cost-to-make-arrays-identical/
// Submission 2207343123 — Accepted, C#

// My thinking: there are only two sensible strategies. Either never
// rearrange and just fix each position in place, which costs
// sum |arr[i] - brr[i]|, or pay k once to rearrange freely and then
// match values in order. After a free rearrangement the cheapest
// pairing is sorted-to-sorted: pairing the smallest remaining arr value
// with the smallest remaining brr value never hurts (the rearrangement
// inequality for absolute differences), so that cost is k +
// sum |sorted(arr)[i] - sorted(brr)[i]|. The answer is the cheaper of
// the two strategies.
public class Solution {
    public long MinCost(int[] arr, int[] brr, long k) {
        long direct = 0;
        for (int i = 0; i < arr.Length; i++) direct += Math.Abs((long)arr[i] - brr[i]);
        Array.Sort(arr);
        Array.Sort(brr);
        long rearranged = k;
        for (int i = 0; i < arr.Length; i++) rearranged += Math.Abs((long)arr[i] - brr[i]);
        return Math.Min(direct, rearranged);
    }
}
