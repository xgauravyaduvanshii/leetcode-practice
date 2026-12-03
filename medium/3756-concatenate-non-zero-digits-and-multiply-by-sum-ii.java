// LeetCode 3756. Concatenate Non-Zero Digits and Multiply by Sum II — Medium
// https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-ii/
// Submission 2208410326 — Accepted, Java (523/523)
//
// My thinking: zeros never contribute, so I keep only the
// positions and values of the non-zero digits. A query then
// becomes a slice of that list, found with binary search. I
// precompute prefix values of the concatenated number modulo
// 1e9+7 (with powers of ten), and prefix sums of the digits,
// so each query's x and digit sum come out in O(1) and the
// answer is x * sum mod 1e9+7.
import java.util.*;

class Solution {
    public int[] sumAndMultiply(String s, int[][] queries) {
        final long MOD = 1000000007L;
        int k = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) != '0') {
                k++;
            }
        }
        int[] positions = new int[k];
        int[] digits = new int[k];
        int idx = 0;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (ch != '0') {
                positions[idx] = i;
                digits[idx] = ch - '0';
                idx++;
            }
        }
        long[] pref = new long[k + 1];
        long[] prefSum = new long[k + 1];
        long[] pow10 = new long[k + 1];
        pow10[0] = 1;
        for (int i = 0; i < k; i++) {
            pref[i + 1] = (pref[i] * 10 + digits[i]) % MOD;
            prefSum[i + 1] = prefSum[i] + digits[i];
            pow10[i + 1] = pow10[i] * 10 % MOD;
        }
        int[] answer = new int[queries.length];
        for (int qi = 0; qi < queries.length; qi++) {
            int l = queries[qi][0];
            int r = queries[qi][1];
            int left = Arrays.binarySearch(positions, l);
            if (left < 0) {
                left = -left - 1;
            }
            int right = Arrays.binarySearch(positions, r);
            if (right < 0) {
                right = -right - 2;
            }
            if (left > right) {
                answer[qi] = 0;
                continue;
            }
            int cnt = right - left + 1;
            long x = (pref[right + 1] - pref[left] * pow10[cnt] % MOD + MOD) % MOD;
            long total = prefSum[right + 1] - prefSum[left];
            answer[qi] = (int) (x * total % MOD);
        }
        return answer;
    }
}
