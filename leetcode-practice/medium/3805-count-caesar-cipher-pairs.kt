// LeetCode 3805. Count Caesar Cipher Pairs — Medium
// https://leetcode.com/problems/count-caesar-cipher-pairs/
// Submission 2208564545 — Accepted, Kotlin (1004/1004)
//
// My thinking: shifting every letter of a word by the same amount does
// not change the gaps between neighbouring letters, so two words are
// similar exactly when their gap patterns match. I turn each word into
// the list of differences between consecutive letters (mod 26) and
// count how many words share each pattern. Words with the same pattern
// form pairs with each other, so each group of size c adds c choose 2
// pairs. Single-letter words all have the empty pattern, so they all
// pair with each other.
class Solution {
    fun countPairs(words: Array<String>): Long {
        val cnt = HashMap<List<Int>, Int>()
        for (w in words) {
            val key = ArrayList<Int>()
            for (i in 0 until w.length - 1) {
                key.add((w[i + 1].code - w[i].code + 26) % 26)
            }
            cnt[key] = (cnt[key] ?: 0) + 1
        }
        var ans = 0L
        for (c in cnt.values) {
            ans += c.toLong() * (c - 1) / 2
        }
        return ans
    }
}
