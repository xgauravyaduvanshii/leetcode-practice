// 3295. Report Spam Message (Medium)
// https://leetcode.com/problems/report-spam-message/
// Submission 2207075270 -- Accepted, Kotlin

class Solution {
    fun reportSpam(message: Array<String>, bannedWords: Array<String>): Boolean {
        // My thinking:
        // Same as the Python version: a message is spam when at least two
        // of its words appear in the banned list, so I put the banned words
        // in a set and count matches, stopping early at two.
        val banned = bannedWords.toSet()
        var count = 0
        for (word in message) {
            if (word in banned) {
                count++
                if (count >= 2) return true
            }
        }
        return false
    }
}
