// LeetCode 2785. Sort Vowels in a String — Medium
// https://leetcode.com/problems/sort-vowels-in-a-string/
// Submission 2205280096 — Accepted, Go
//
// My thinking: same idea as the Python version — collect the
// vowels, sort them by byte value, and write them back into
// the vowel positions.
func sortVowels(s string) string {
    isVowel := func(c byte) bool {
        switch c {
        case 'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U':
            return true
        }
        return false
    }
    chars := []byte(s)
    vs := []byte{}
    for _, c := range chars {
        if isVowel(c) {
            vs = append(vs, c)
        }
    }
    sort.Slice(vs, func(i, j int) bool { return vs[i] < vs[j] })
    k := 0
    for i, c := range chars {
        if isVowel(c) {
            chars[i] = vs[k]
            k++
        }
    }
    return string(chars)
}
