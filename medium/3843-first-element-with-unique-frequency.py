# LeetCode 3843. First Element with Unique Frequency — Medium
# https://leetcode.com/problems/first-element-with-unique-frequency/
# Submission 2208713468 — Accepted, Python3 (958/958)
#
# My thinking: a value's frequency is "unique" when no other value
# occurs that many times, so I need the frequency of each frequency.
# One pass counts how often each value appears; a second count over
# those counts tells me, for each frequency, how many values share
# it. Then I scan the array from the left and return the first value
# whose frequency is held by exactly one value — that is the first
# element with a unique frequency. If no value qualifies, the answer
# is -1.
from collections import Counter
from typing import List


class Solution:
    def firstUniqueFreq(self, nums: List[int]) -> int:
        freq = Counter(nums)
        freq_of_freq = Counter(freq.values())
        for x in nums:
            if freq_of_freq[freq[x]] == 1:
                return x
        return -1
