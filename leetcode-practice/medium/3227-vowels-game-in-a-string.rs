// LeetCode 3227. Vowels Game in a String — Medium
// https://leetcode.com/problems/vowels-game-in-a-string/
// Submission 2206824504 — Accepted, Rust
//
// My thinking: same idea as the Python version — Alice wins
// exactly when the string contains any vowel (odd total: she
// takes the whole string; even total: she leaves one vowel
// Bob cannot remove; no vowels: she cannot move).

impl Solution {
    pub fn does_alice_win(s: String) -> bool {
        s.chars().any(|c| matches!(c, 'a' | 'e' | 'i' | 'o' | 'u'))
    }
}
