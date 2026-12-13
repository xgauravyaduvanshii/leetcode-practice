// LeetCode 3843. First Element with Unique Frequency — Medium
// https://leetcode.com/problems/first-element-with-unique-frequency/
// Submission 2208714677 — Accepted, Java (958/958)
//
// My thinking: a value's frequency is "unique" when no other value
// occurs that many times, so I need the frequency of each frequency.
// One pass counts how often each value appears; a second count over
// those counts tells me, for each frequency, how many values share
// it. Then I scan the array from the left and return the first value
// whose frequency is held by exactly one value — that is the first
// element with a unique frequency. If no value qualifies, the answer
// is -1.
class Solution {
    public int firstUniqueFreq(int[] nums) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : nums) freq.put(x, freq.getOrDefault(x, 0) + 1);
        Map<Integer, Integer> freqOfFreq = new HashMap<>();
        for (int c : freq.values()) freqOfFreq.put(c, freqOfFreq.getOrDefault(c, 0) + 1);
        for (int x : nums) {
            if (freqOfFreq.get(freq.get(x)) == 1) return x;
        }
        return -1;
    }
}
