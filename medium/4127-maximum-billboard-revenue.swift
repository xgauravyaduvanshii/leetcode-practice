// LeetCode 4127. Maximum Billboard Revenue — Medium
// https://leetcode.com/problems/maximum-billboard-revenue/
// Submission 2209534491 — Accepted, Swift
//
// My thinking: same idea as the Python version — with positions
// sorted, pref[i] is the best revenue using cities up to i with the
// gap rule, and suff[i] the best from i onward — both are weighted
// interval scheduling by binary search. A digital billboard at i
// earns boost * revenue[i] but needs 2*gap clearance, so I add the
// best revenue from cities at most positions[i] - 2*gap and from
// cities at least positions[i] + 2*gap. The answer is the best of no
// digital billboard and each digital choice.
class Solution {
    func maxRevenue(_ positions: [Int], _ revenue: [Int], _ gap: Int, _ boost: Int) -> Int {
        let n = positions.count
        func upperBound(_ value: Int, _ end: Int) -> Int {
            var lo = 0
            var hi = end
            while lo < hi {
                let mid = (lo + hi) / 2
                if positions[mid] <= value {
                    lo = mid + 1
                } else {
                    hi = mid
                }
            }
            return lo
        }
        func lowerBound(_ value: Int, _ start: Int) -> Int {
            var lo = start
            var hi = n
            while lo < hi {
                let mid = (lo + hi) / 2
                if positions[mid] < value {
                    lo = mid + 1
                } else {
                    hi = mid
                }
            }
            return lo
        }
        var pref = [Int](repeating: 0, count: n)
        for i in 0..<n {
            let j = upperBound(positions[i] - gap, i) - 1
            let take = revenue[i] + (j >= 0 ? pref[j] : 0)
            pref[i] = i == 0 ? take : max(pref[i - 1], take)
        }
        var suff = [Int](repeating: 0, count: n)
        for i in (0..<n).reversed() {
            let j = lowerBound(positions[i] + gap, i + 1)
            let take = revenue[i] + (j < n ? suff[j] : 0)
            suff[i] = i == n - 1 ? take : max(suff[i + 1], take)
        }
        var ans = pref[n - 1]
        for i in 0..<n {
            let left = upperBound(positions[i] - 2 * gap, i) - 1
            let right = lowerBound(positions[i] + 2 * gap, i + 1)
            let cand = boost * revenue[i] + (left >= 0 ? pref[left] : 0) + (right < n ? suff[right] : 0)
            ans = max(ans, cand)
        }
        return ans
    }
}
