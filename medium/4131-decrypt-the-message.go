// LeetCode 4131. Decrypt the Message — Medium
// https://leetcode.com/problems/decrypt-the-message/
// Submission 2211119348 — Accepted, Go (831/831 testcases)
//
// My thinking: each word carries its shift after a '#'. I split the
// message into words, split each word at the '#', and shift every
// letter backwards by the key modulo 26, wrapping around the alphabet.
// Words are then joined back with single spaces.
import (
    "strconv"
    "strings"
)

func decryptMessage(s string) string {
    tokens := strings.Split(s, " ")
    words := make([]string, len(tokens))
    for i, token := range tokens {
        pos := strings.Index(token, "#")
        word := token[:pos]
        key, _ := strconv.Atoi(token[pos+1:])
        shift := key % 26
        chars := []byte(word)
        for j, c := range chars {
            chars[j] = byte('a' + (int(c-'a')-shift+26)%26)
        }
        words[i] = string(chars)
    }
    return strings.Join(words, " ")
}
