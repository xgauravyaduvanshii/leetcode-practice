// LeetCode 4106. Find Mismatched Segments Between Two Strings — Medium
// https://leetcode.com/problems/find-mismatched-segments-between-two-strings/
// Submission 2209495391 — Accepted, Swift
//
// My thinking: same idea as the Python version — I walk both strings
// together and cut out each maximal run of indices where the
// characters differ; each run gives one [sub1, sub2] pair, in order.
class Solution {
    func findMismatchedSegments(_ s1: String, _ s2: String) -> [[String]] {
        let a = Array(s1)
        let b = Array(s2)
        var res: [[String]] = []
        var i = 0
        let n = a.count
        while i < n {
            if a[i] == b[i] {
                i += 1
                continue
            }
            var j = i
            while j < n && a[j] != b[j] {
                j += 1
            }
            res.append([String(a[i..<j]), String(b[i..<j])])
            i = j
        }
        return res
    }
}
