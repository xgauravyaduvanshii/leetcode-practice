// 3305. Count of Substrings Containing Every Vowel and K Consonants I (Medium)
// https://leetcode.com/problems/count-of-substrings-containing-every-vowel-and-k-consonants-i/
// Submission 2207092941 -- Accepted, Rust

impl Solution {
    pub fn count_of_substrings(word: String, k: i32) -> i32 {
        // My thinking:
        // Same brute force as the Python version: the limits are small,
        // so for every start I grow the end, tracking the vowels seen in
        // a bitmask and the consonant count, and stop early once the
        // consonants pass k. A window counts when all five vowel bits are
        // set and the consonant count equals k.
        let bytes = word.as_bytes();
        let n = bytes.len();
        let mut total = 0;
        for start in 0..n {
            let mut mask: u32 = 0;
            let mut cons = 0;
            for end in start..n {
                match bytes[end] {
                    b'a' => mask |= 1,
                    b'e' => mask |= 2,
                    b'i' => mask |= 4,
                    b'o' => mask |= 8,
                    b'u' => mask |= 16,
                    _ => {
                        cons += 1;
                        if cons > k {
                            break;
                        }
                    }
                }
                if mask == 31 && cons == k {
                    total += 1;
                }
            }
        }
        total
    }
}
