// LeetCode 4021. Minimum Operations to Make a Rotated Palindrome I — Medium
// https://leetcode.com/problems/minimum-operations-to-make-a-rotated-palindrome-i/
// Submission 2209286749 — Accepted, Swift
//
// My thinking: rotating left r times costs r operations, and after
// that rotation the string is fixed, so I only need the cheapest
// way to turn that rotated string into a palindrome. A mirrored
// pair of letters can be made equal by moving either one around
// the alphabet, which costs min(d, 26 - d) where d is their
// distance apart. I try every rotation r from 0 to n - 1, add the
// rotation cost to the palindrome-fixing cost of that rotation,
// and keep the minimum. Doubling the letter array lets each
// rotation read as a plain slice.
class Solution {
    func minOperations(_ s: String) -> Int {
        let a = s.utf8.map { Int($0) - 97 }
        let b = a + a
        let n = a.count
        var best = Int.max
        for r in 0..<n { var cost = r; for i in 0..<n / 2 { let d = abs(b[r + i] - b[r + n - 1 - i]); cost += d <= 13 ? d : 26 - d }; best = min(best, cost) }
        return best
    }
}
