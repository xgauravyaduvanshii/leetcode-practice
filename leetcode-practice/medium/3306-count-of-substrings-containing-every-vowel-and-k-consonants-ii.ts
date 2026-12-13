// LeetCode 3306. Count of Substrings Containing Every Vowel and K Consonants II — Medium
// https://leetcode.com/problems/count-of-substrings-containing-every-vowel-and-k-consonants-ii/
// Submission 2207095472 — Accepted, TypeScript
//
// My thinking: same idea as the Python version — exactly k consonants
// is "at least k" minus "at least k + 1", and one threshold is counted
// with a sliding window that shrinks the left edge while the window
// stays valid, adding left + 1 substrings for each right edge.

function countOfSubstrings(word: string, k: number): number {
    const vowels = new Set(["a", "e", "i", "o", "u"]);

    function atLeast(need: number): number {
        const counts = new Map<string, number>();
        let cons = 0;
        let left = 0;
        let total = 0;
        for (let right = 0; right < word.length; right++) {
            const ch = word[right];
            if (vowels.has(ch)) {
                counts.set(ch, (counts.get(ch) ?? 0) + 1);
            } else {
                cons++;
            }
            // Shrink the left edge while the window stays valid.
            while (left <= right && counts.size === 5 && cons >= need) {
                const first = word[left];
                if (vowels.has(first)) {
                    if ((counts.get(first) ?? 0) > 1) {
                        counts.set(first, (counts.get(first) ?? 0) - 1);
                        left++;
                    } else {
                        break;
                    }
                } else if (cons > need) {
                    cons--;
                    left++;
                } else {
                    break;
                }
            }
            if (counts.size === 5 && cons >= need) {
                total += left + 1;
            }
        }
        return total;
    }

    return atLeast(k) - atLeast(k + 1);
}
