// LeetCode 4063. Longest Subarray Divisible by K with At Most One Negation I — Medium
// https://leetcode.com/problems/longest-subarray-divisible-by-k-with-at-most-one-negation-i/
// Submission 2209430669 — Accepted, Swift
//
// My thinking: same idea as the Python version — with prefix sums P,
// a subarray [l..r) is valid without any negation when P[r] and P[l]
// share the same remainder mod k, and with one negation of nums[t]
// when P[r] - 2*nums[t] has the same remainder as P[l] for some
// l <= t. I record the earliest index for each remainder, then for
// each r I check the plain case and every t < r.
class Solution {
    func longestSubarray(_ nums: [Int], _ k: Int) -> Int {
        let n = nums.count
        var P = [Int](repeating: 0, count: n + 1)
        for i in 0..<n {
            P[i + 1] = P[i] + nums[i]
        }
        var first: [Int: Int] = [0: 0]
        var ans = 0
        for r in 1...n {
            let pr = ((P[r] % k) + k) % k
            if let l = first[pr] {
                ans = max(ans, r - l)
            }
            for t in 0..<r {
                let rem = ((P[r] - 2 * nums[t]) % k + k) % k
                if let l = first[rem], l <= t {
                    ans = max(ans, r - l)
                }
            }
            if first[pr] == nil {
                first[pr] = r
            }
        }
        return ans
    }
}
