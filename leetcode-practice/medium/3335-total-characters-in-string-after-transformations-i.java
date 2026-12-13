// 3335. Total Characters in String After Transformations I (Medium)
// https://leetcode.com/problems/total-characters-in-string-after-transformations-i/
// Submission 2207123724 -- Accepted, Java

class Solution {
    public int lengthAfterTransformations(String s, int t) {
        // My thinking:
        // Same as the Python version: only the count of each letter
        // matters. In one step every letter moves to the next one,
        // except 'z', which becomes both 'a' and 'b', so the new count
        // of 'a' is the old count of 'z', the new count of 'b' is the
        // old count of 'a' plus the old count of 'z', and every other
        // letter takes the count of the letter before it. Repeating
        // that t times over 26 counts and adding them up, modulo
        // 1,000,000,007 at every step, gives the final length.
        final int MOD = 1_000_000_007;
        int[] cnt = new int[26];
        for (int i = 0; i < s.length(); i++) cnt[s.charAt(i) - 'a']++;
        for (int step = 0; step < t; step++) {
            int z = cnt[25];
            int[] next = new int[26];
            next[0] = z;
            next[1] = (int) ((cnt[0] + (long) z) % MOD);
            for (int i = 2; i < 26; i++) next[i] = cnt[i - 1];
            cnt = next;
        }
        long total = 0;
        for (int c : cnt) total += c;
        return (int) (total % MOD);
    }
}
