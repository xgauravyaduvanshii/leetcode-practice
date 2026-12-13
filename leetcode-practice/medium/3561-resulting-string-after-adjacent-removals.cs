// LeetCode 3561. Resulting String After Adjacent Removals — Medium
// https://leetcode.com/problems/resulting-string-after-adjacent-removals/
// Submission 2207811218 — Accepted, C# (919/919)

// My thinking: same idea as the Python version — scan left to
// right keeping a stack of the surviving prefix. A new letter
// only ever meets the last survivor, so if the two are
// consecutive in the alphabet (circular — 'a' and 'z' count, a
// difference of 1 or 25 mod 26) they cancel each other: pop
// the stack and drop the letter. Otherwise push the letter.
// Whatever is left in the stack is the final string, because
// every removal happens at the boundary between the new letter
// and the survivors.
public class Solution {
    public string ResultingString(string s) {
        var stack = new List<char>();
        foreach (char ch in s) {
            if (stack.Count > 0) {
                int diff = (ch - stack[stack.Count - 1] + 26) % 26;
                if (diff == 1 || diff == 25) {
                    stack.RemoveAt(stack.Count - 1);
                    continue;
                }
            }
            stack.Add(ch);
        }
        return new string(stack.ToArray());
    }
}
