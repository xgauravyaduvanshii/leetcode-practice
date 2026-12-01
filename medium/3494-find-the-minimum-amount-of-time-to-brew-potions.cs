// LeetCode 3494. Find the Minimum Amount of Time to Brew Potions — Medium
// https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions/
// Submission 2207471634 — Accepted, C#

// My thinking: same idea as the Python version — a potion has to flow
// from wizard to wizard with no waiting in between, so the whole
// potion is one solid block: if it starts at time s, wizard i
// finishes it at s + (skill[0] + ... + skill[i]) * mana. Wizard i can
// only start this potion once he has finished the previous one, so s
// must be at least finish[i] minus the time the potion spends with the
// wizards before i, for every i — take the largest of those lower
// bounds. Then every wizard's finish time for this potion is s plus
// his prefix sum times the mana, and the last wizard's finish time
// after the last potion is the answer. Times use long, since skill *
// mana * counts can exceed the int range.
public class Solution {
    public long MinTime(int[] skill, int[] mana) {
        int n = skill.Length;
        long[] pref = new long[n];
        long total = 0;
        for (int i = 0; i < n; i++) {
            total += skill[i];
            pref[i] = total;
        }
        long[] finish = new long[n];
        foreach (int mj in mana) {
            long start = 0;
            for (int i = 0; i < n; i++) {
                long before = i > 0 ? pref[i - 1] : 0;
                long cand = finish[i] - before * mj;
                if (cand > start) start = cand;
            }
            for (int i = 0; i < n; i++) {
                finish[i] = start + pref[i] * mj;
            }
        }
        return finish[n - 1];
    }
}
