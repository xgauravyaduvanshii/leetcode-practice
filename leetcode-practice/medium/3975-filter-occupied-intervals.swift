// LeetCode 3975. Filter Occupied Intervals — Medium
// https://leetcode.com/problems/filter-occupied-intervals/
// Submission 2209119137 — Accepted, Swift
//
// My thinking: same idea as the Python version — first I sort the
// occupied intervals and merge any that overlap or touch (a start at
// most one past the previous end joins it, since the intervals cover
// whole integer days). Then each merged interval either misses the
// free window entirely and stays as it is, or I cut the free window
// out of it: I keep the part before freeStart and the part after
// freeEnd, whichever of those exist.
class Solution {
    func filterOccupiedIntervals(_ occupiedIntervals: [[Int]], _ freeStart: Int, _ freeEnd: Int) -> [[Int]] {
        let intervals = occupiedIntervals.sorted { $0[0] < $1[0] }
        var merged: [[Int]] = []
        for iv in intervals {
            let s = iv[0], e = iv[1]
            if let last = merged.last, s <= last[1] + 1 {
                merged[merged.count - 1][1] = max(last[1], e)
            } else {
                merged.append([s, e])
            }
        }
        var ans: [[Int]] = []
        for iv in merged {
            let s = iv[0], e = iv[1]
            if e < freeStart || s > freeEnd {
                ans.append([s, e])
            } else {
                if s < freeStart {
                    ans.append([s, freeStart - 1])
                }
                if e > freeEnd {
                    ans.append([freeEnd + 1, e])
                }
            }
        }
        return ans
    }
}
