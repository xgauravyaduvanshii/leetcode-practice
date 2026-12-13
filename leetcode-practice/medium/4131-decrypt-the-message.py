# LeetCode 4131. Decrypt the Message — Medium
# https://leetcode.com/problems/decrypt-the-message/
# Submission 2210402951 — Accepted, Python3 (831/831 testcases)
#
# My thinking: each word carries its shift after a '#'. I split the
# message into words, split each word at its last '#', and shift every
# letter backwards by the key modulo 26, wrapping around the alphabet.
# Words are then joined back with single spaces.
class Solution:
    def decryptMessage(self, s: str) -> str:
        out = []
        for token in s.split(' '):
            word, key = token.rsplit('#', 1)
            shift = int(key) % 26
            out.append(''.join(chr((ord(c) - 97 - shift) % 26 + 97) for c in word))
        return ' '.join(out)
