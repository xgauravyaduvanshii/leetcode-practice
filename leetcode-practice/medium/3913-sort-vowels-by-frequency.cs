// LeetCode 3913. Sort Vowels by Frequency — Medium
// https://leetcode.com/problems/sort-vowels-by-frequency/
// Submission 2208894181 — Accepted, C# (999/999 testcases)
//
// My thinking: same idea as the Python version — only the vowels
// move, every consonant stays exactly where it is. I count how
// often each vowel appears and note where each vowel first shows
// up, then order the vowels by decreasing frequency, breaking ties
// by first occurrence. I lay those vowels out in that order (each
// one repeated as many times as it occurs) and write them back into
// the vowel slots from left to right, so the most frequent vowel
// fills the earliest vowel slots. Counting and sorting five vowels
// is O(n) time.
public class Solution {
    public string SortVowels(string s) {
        var vowels = new HashSet<char> { 'a', 'e', 'i', 'o', 'u' };
        var freq = new Dictionary<char, int>();
        var first = new Dictionary<char, int>();
        for (int i = 0; i < s.Length; i++) {
            char ch = s[i];
            if (vowels.Contains(ch)) {
                freq[ch] = freq.GetValueOrDefault(ch) + 1;
                if (!first.ContainsKey(ch)) first[ch] = i;
            }
        }
        var order = freq.Keys.OrderByDescending(v => freq[v]).ThenBy(v => first[v]).ToList();
        var pool = new List<char>();
        foreach (char v in order)
            for (int t = 0; t < freq[v]; t++) pool.Add(v);
        var res = s.ToCharArray();
        int j = 0;
        for (int i = 0; i < res.Length; i++) {
            if (vowels.Contains(res[i])) res[i] = pool[j++];
        }
        return new string(res);
    }
}
