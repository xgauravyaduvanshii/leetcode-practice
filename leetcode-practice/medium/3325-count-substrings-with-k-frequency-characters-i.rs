// 3325. Count Substrings With K-Frequency Characters I (Medium)
// https://leetcode.com/problems/count-substrings-with-k-frequency-characters-i/
// Submission 2207112644 -- Accepted, Rust

impl Solution {
    pub fn number_of_substrings(s: String, k: i32) -> i32 {
        // My thinking:
        // Same brute force as the Python version: the string is at most
        // 3000 long, so for every start I grow the end one character at
        // a time, keeping the counts of the letters seen and the biggest
        // count so far. Once some letter has appeared k times the window
        // is valid, and it stays valid as it keeps growing, so I count
        // it and move on.
        let bytes = s.as_bytes();
        let n = bytes.len();
        let mut total = 0;
        for left in 0..n {
            let mut freq = [0i32; 26];
            let mut best = 0;
            for right in left..n {
                let idx = (bytes[right] - b'a') as usize;
                freq[idx] += 1;
                if freq[idx] > best {
                    best = freq[idx];
                }
                if best >= k {
                    total += 1;
                }
            }
        }
        total
    }
}
