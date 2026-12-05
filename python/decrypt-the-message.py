# LeetCode decrypt-the-message
# https://leetcode.com/problems/decrypt-the-message/
# Language: Python3
# Submission: 2210163724
# Submitted: 2026-12-05 15:47:42 UTC
# Runtime: 1086 ms, Memory: 22.1 MB


class Solution:
    def decryptMessage(self, s: str) -> str:
        tokens = s.split()
        result = []
        for token in tokens:
            word, key = token.split('#')
            shift = int(key) % 26
            decrypted = ""
            for char in word:
                position = ord(char) - ord('a')
                new_position = (position - shift) % 26
                new_char = chr(ord('a') + new_position)
                decrypted += new_char
            result.append(decrypted)
        return " ".join(result)
