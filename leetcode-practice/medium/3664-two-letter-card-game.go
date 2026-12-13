// LeetCode 3664. Two-Letter Card Game — Medium
// https://leetcode.com/problems/two-letter-card-game/
// Submission 2208055107 — Accepted, Go (844/844)
//
// My thinking: same idea as the Python version — only cards
// containing x can be used, and the "xx" cards pair with any
// one-sided card but never with each other, while an "xa"
// card never pairs with a "?x" card, so the two sides are
// independent except for how the "xx" cards are split between
// them. On one side with letter counts cnt, total sum and h
// "xx" cards assigned, the most pairs is min((sum + h) / 2,
// sum - max(cnt) + h, sum): at most half the cards pair up,
// at most sum - max(cnt) one-sided pairs avoid the majority
// letter, and every pair needs at least one one-sided card.
// I try every split of the "xx" cards between the two sides
// and take the best total. O(n) time, O(1) extra space.
func score(cards []string, x byte) int {
	first := map[byte]int{}
	second := map[byte]int{}
	double := 0
	for _, card := range cards {
		if card[0] == x && card[1] == x {
			double++
		} else if card[0] == x {
			first[card[1]]++
		} else if card[1] == x {
			second[card[0]]++
		}
	}
	bestSide := func(counts map[byte]int, wildcards int) int {
		total := 0
		most := 0
		for _, c := range counts {
			total += c
			if c > most {
				most = c
			}
		}
		if total == 0 {
			return 0
		}
		pairs := (total + wildcards) / 2
		if alt := total - most + wildcards; alt < pairs {
			pairs = alt
		}
		if total < pairs {
			pairs = total
		}
		return pairs
	}
	best := 0
	for h := 0; h <= double; h++ {
		total := bestSide(first, h) + bestSide(second, double-h)
		if total > best {
			best = total
		}
	}
	return best
}
