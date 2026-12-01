// LeetCode 3403. Find the Lexicographically Largest String From the Box I — Medium
// https://leetcode.com/problems/find-the-lexicographically-largest-string-from-the-box-i/
// Submission 2207301690 — Accepted, C#

// My thinking: any piece of a split has to leave at least one character
// for every other piece, so a piece can be at most n - numFriends + 1
// characters long. For two or more friends, every substring of word that
// short can appear as a piece — a first piece, a last piece, or (with
// three or more friends) a middle piece — and the longest substring of
// length at most that bound is always attainable: if it started in the
// middle, the suffix starting there would be longer and larger still.
// So the answer is simply the lexicographically largest substring of
// word of length at most n - numFriends + 1. For a fixed start, longer
// is better (a string beats its own prefix), so the answer is the first
// that many characters of the lexicographically largest suffix of word.
// I find that suffix by comparing starts pairwise, then cut it to the
// allowed length. With one friend there is only one split, the whole
// word, so that case is special.
public class Solution {
    public string AnswerString(string word, int numFriends) {
        if (numFriends == 1) return word;
        int n = word.Length;
        int k = n - numFriends + 1;
        int best = 0;
        for (int i = 1; i < n; i++) {
            int j = 0;
            while (i + j < n && best + j < n && word[i + j] == word[best + j]) j++;
            if (i + j < n && (best + j >= n || word[i + j] > word[best + j])) best = i;
        }
        return word.Substring(best, Math.Min(k, n - best));
    }
}
