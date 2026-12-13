// LeetCode 3799. Word Squares II — Medium
// https://leetcode.com/problems/word-squares-ii/
// Submission 2208557018 — Accepted, Rust (1012/1012)
//
// My thinking: only the four corners of the square are constrained,
// so any 4 distinct words can be arranged as top, left, right, bottom
// and checked directly: top[0] must equal left[0], top[3] must equal
// right[0], bottom[0] must equal left[3], and bottom[3] must equal
// right[3]. With at most 15 words there are only 15*14*13*12 ordered
// 4-tuples, so I try them all, collect the ones that fit, and sort
// the result lexicographically.
impl Solution {
    pub fn word_squares(words: Vec<String>) -> Vec<Vec<String>> {
        let n = words.len();
        let bytes: Vec<&[u8]> = words.iter().map(|w| w.as_bytes()).collect();
        let mut ans: Vec<Vec<String>> = Vec::new();
        for i in 0..n {
            for j in 0..n {
                if j == i {
                    continue;
                }
                for k in 0..n {
                    if k == i || k == j {
                        continue;
                    }
                    for l in 0..n {
                        if l == i || l == j || l == k {
                            continue;
                        }
                        if bytes[i][0] == bytes[j][0]
                            && bytes[i][3] == bytes[k][0]
                            && bytes[l][0] == bytes[j][3]
                            && bytes[l][3] == bytes[k][3]
                        {
                            ans.push(vec![words[i].clone(), words[j].clone(), words[k].clone(), words[l].clone()]);
                        }
                    }
                }
            }
        }
        ans.sort();
        ans
    }
}
